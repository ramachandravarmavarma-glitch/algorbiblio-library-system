// Search Laboratory JavaScript
document.addEventListener("DOMContentLoaded", function () {
    let currentDataset = [];
    let searchSteps = [];
    let currentStepIndex = -1;
    let animInterval = null;
    let searchResultData = null;

    const nodesContainer = document.getElementById('search-nodes-container');
    const matchedBookContainer = document.getElementById('matched-book-container');
    const traceTableBody = document.getElementById('trace-table-body');
    const stepExplanation = document.getElementById('step-explanation-box');

    const btnRun = document.getElementById('btn-run-search');
    const btnReset = document.getElementById('btn-reset-search');
    const btnPlay = document.getElementById('btn-anim-play');
    const btnPause = document.getElementById('btn-anim-pause');
    const btnStep = document.getElementById('btn-anim-step');
    const btnRandom = document.getElementById('btn-pick-random');
    const animSpeed = document.getElementById('anim-speed');
    const stepBadge = document.getElementById('step-counter-badge');

    const metricComparisons = document.getElementById('metric-comparisons');
    const metricTime = document.getElementById('metric-time');
    const metricStatus = document.getElementById('metric-status');
    const metricMatches = document.getElementById('metric-matches');

    // Load initial book dataset
    fetchBooks();

    function fetchBooks() {
        fetch('/api/books')
            .then(res => res.json())
            .then(books => {
                currentDataset = books;
                renderDatasetNodes(currentDataset);
            })
            .catch(err => console.error("Error fetching books:", err));
    }

    function renderDatasetNodes(data) {
        nodesContainer.innerHTML = '';
        if (!data || data.length === 0) {
            nodesContainer.innerHTML = '<div class="text-muted p-4">No books in repository.</div>';
            return;
        }

        const field = document.getElementById('search-field').value;
        data.forEach((book, idx) => {
            const node = document.createElement('div');
            node.className = 'search-card-node';
            node.id = `node-${idx}`;
            
            let valDisplay = book[field] !== undefined ? book[field] : book.book_id;
            
            node.innerHTML = `
                <div class="node-idx">[${idx}]</div>
                <div class="node-id">${book.book_id}</div>
                <div class="node-val" title="${valDisplay}">${valDisplay}</div>
            `;
            nodesContainer.appendChild(node);
        });
    }

    // Pick random target
    if (btnRandom) {
        btnRandom.addEventListener('click', function () {
            if (currentDataset.length === 0) return;
            const field = document.getElementById('search-field').value;
            const randItem = currentDataset[Math.floor(Math.random() * currentDataset.length)];
            document.getElementById('search-target').value = randItem[field];
        });
    }

    // Run search
    btnRun.addEventListener('click', function () {
        const alg = document.getElementById('search-algorithm').value;
        const field = document.getElementById('search-field').value;
        const target = document.getElementById('search-target').value.trim();

        if (!target) {
            alert("Please enter a target search value.");
            return;
        }

        resetSearchUI();
        btnRun.disabled = true;
        btnRun.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Searching...';

        fetch('/api/search', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ algorithm: alg, field: field, target: target })
        })
        .then(res => res.json())
        .then(data => {
            btnRun.disabled = false;
            btnRun.innerHTML = '<i class="bi bi-play-fill me-1"></i> Run Search';

            searchResultData = data;
            if (data.algorithm === 'Binary Search' && data.sorted_data) {
                currentDataset = data.sorted_data;
                renderDatasetNodes(currentDataset);
            }

            searchSteps = data.steps || [];
            currentStepIndex = -1;

            // Update top metrics
            metricComparisons.textContent = data.comparisons;
            metricTime.innerHTML = `${data.execution_time_us} <span class="fs-6">μs</span>`;
            metricStatus.textContent = data.found_count > 0 ? "FOUND" : "NOT FOUND";
            metricStatus.className = `display-6 fw-bold font-mono ${data.found_count > 0 ? 'text-success' : 'text-danger'}`;
            metricMatches.textContent = data.found_count;

            // Render matched books details
            renderMatchedDetails(data.found_books);

            // Enable playback buttons
            if (searchSteps.length > 0) {
                btnPlay.disabled = false;
                btnStep.disabled = false;
                stepBadge.textContent = `Step: 0 / ${searchSteps.length}`;
                // Auto play first step or full sequence
                playAnimation();
            } else {
                stepExplanation.textContent = "Search finished without steps (empty dataset).";
            }
        })
        .catch(err => {
            btnRun.disabled = false;
            btnRun.innerHTML = '<i class="bi bi-play-fill me-1"></i> Run Search';
            console.error("Search error:", err);
            alert("An error occurred during search execution.");
        });
    });

    function renderMatchedDetails(books) {
        if (!books || books.length === 0) {
            matchedBookContainer.innerHTML = `
                <div class="p-3 rounded text-center border border-danger border-opacity-25" style="background: rgba(239, 68, 68, 0.1);">
                    <i class="bi bi-x-circle-fill text-danger fs-2 d-block mb-1"></i>
                    <h6 class="fw-bold text-white">Target Not Found</h6>
                    <p class="small text-secondary mb-0">No record in the dataset matched the search criteria.</p>
                </div>
            `;
            return;
        }

        let html = '';
        books.forEach(b => {
            html += `
                <div class="p-3 rounded mb-2 glass-card border-success" style="background: rgba(16, 185, 129, 0.1);">
                    <div class="d-flex justify-content-between align-items-center mb-1">
                        <span class="badge bg-success font-mono">Book ID: ${b.book_id}</span>
                        <span class="badge ${b.status === 'Available' ? 'badge-available' : 'badge-issued'}">${b.status}</span>
                    </div>
                    <h6 class="fw-bold text-white mb-1">${b.title}</h6>
                    <div class="small text-secondary mb-1"><i class="bi bi-person me-1"></i> Author: <span class="text-white">${b.author}</span></div>
                    <div class="small text-muted font-mono"><i class="bi bi-tag me-1"></i> ${b.category} • Year: ${b.year} • ISBN: ${b.isbn}</div>
                </div>
            `;
        });
        matchedBookContainer.innerHTML = html;
    }

    function applyStep(index) {
        if (index < 0 || index >= searchSteps.length) return;
        const step = searchSteps[index];
        stepBadge.textContent = `Step: ${index + 1} / ${searchSteps.length}`;

        // Reset previous node temporary classes (except discarded)
        const allNodes = document.querySelectorAll('.search-card-node');

        // Remove existing indicator arrows
        document.querySelectorAll('.probe-indicator-arrow').forEach(a => a.remove());

        if (searchResultData.algorithm === 'Linear Search') {
            allNodes.forEach(n => {
                n.classList.remove('node-checking');
            });

            const targetNode = document.getElementById(`node-${step.index}`);
            if (targetNode) {
                targetNode.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
                
                // Add floating hop arrow
                const arrow = document.createElement('div');
                arrow.className = 'probe-indicator-arrow';
                arrow.innerHTML = '<i class="bi bi-caret-down-fill"></i>';
                targetNode.appendChild(arrow);

                if (step.matched) {
                    targetNode.classList.add('node-matched', 'celebrate-match');
                } else {
                    targetNode.classList.add('node-checking');
                }
            }
            stepExplanation.innerHTML = `<span class="badge bg-warning text-dark me-2 font-mono">PROBING</span> ${step.explanation}`;

            // Add trace row
            addTraceRow(step.step_number, `Index ${step.index} (${step.current_value})`, step.matched ? 'Match Found' : 'Mismatch', 'None');
        } else {
            // Binary Search
            allNodes.forEach(n => {
                n.classList.remove('node-mid');
            });

            // Gray out eliminated range
            if (step.eliminated_range && step.eliminated_range.length === 2) {
                for (let k = step.eliminated_range[0]; k <= step.eliminated_range[1]; k++) {
                    const el = document.getElementById(`node-${k}`);
                    if (el) el.classList.add('node-discarded');
                }
            }

            const midNode = document.getElementById(`node-${step.mid}`);
            if (midNode) {
                midNode.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
                
                // Add floating hop arrow
                const arrow = document.createElement('div');
                arrow.className = 'probe-indicator-arrow';
                arrow.innerHTML = '<i class="bi bi-caret-down-fill text-cyan"></i>';
                midNode.appendChild(arrow);

                if (step.relation === 'equal') {
                    midNode.classList.add('node-matched', 'celebrate-match');
                } else {
                    midNode.classList.add('node-mid');
                }
            }

            stepExplanation.innerHTML = `<span class="badge bg-info text-dark me-2 font-mono">BISECTION</span> ${step.explanation}`;
            addTraceRow(
                step.step_number,
                `Mid index ${step.mid} (${step.mid_value})`,
                step.relation === 'equal' ? 'Exact Match (==)' : (step.relation === 'greater_than_mid' ? 'Target > Mid' : 'Target < Mid'),
                step.eliminated_range && step.eliminated_range.length ? `[${step.eliminated_range[0]}..${step.eliminated_range[1]}]` : 'None'
            );
        }

        // If last step and matched, highlight all matches with celebration burst
        if (index === searchSteps.length - 1 && searchResultData.found_indices) {
            searchResultData.found_indices.forEach(idx => {
                const node = document.getElementById(`node-${idx}`);
                if (node) {
                    node.classList.remove('node-discarded');
                    node.classList.add('node-matched', 'celebrate-match');
                }
            });
        }
    }

    function addTraceRow(sNum, val, action, elim) {
        if (currentStepIndex === 0) {
            traceTableBody.innerHTML = '';
        }
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td class="font-mono text-cyan">${sNum}</td>
            <td class="fw-semibold">${val}</td>
            <td><span class="badge bg-secondary font-mono">${action}</span></td>
            <td class="text-muted font-mono">${elim}</td>
        `;
        traceTableBody.appendChild(tr);
    }

    function playAnimation() {
        if (animInterval) clearInterval(animInterval);
        btnPlay.disabled = true;
        btnPause.disabled = false;

        const delay = parseInt(animSpeed.value, 10);
        animInterval = setInterval(() => {
            currentStepIndex++;
            if (currentStepIndex < searchSteps.length) {
                applyStep(currentStepIndex);
            } else {
                pauseAnimation();
            }
        }, delay);
    }

    function pauseAnimation() {
        if (animInterval) {
            clearInterval(animInterval);
            animInterval = null;
        }
        btnPlay.disabled = false;
        btnPause.disabled = true;
    }

    btnPlay.addEventListener('click', playAnimation);
    btnPause.addEventListener('click', pauseAnimation);

    btnStep.addEventListener('click', function () {
        pauseAnimation();
        currentStepIndex++;
        if (currentStepIndex < searchSteps.length) {
            applyStep(currentStepIndex);
        } else {
            currentStepIndex = searchSteps.length - 1;
        }
    });

    btnReset.addEventListener('click', function () {
        resetSearchUI();
        fetchBooks();
    });

    function resetSearchUI() {
        pauseAnimation();
        searchSteps = [];
        currentStepIndex = -1;
        btnPlay.disabled = true;
        btnPause.disabled = true;
        btnStep.disabled = true;
        stepBadge.textContent = 'Step: 0 / 0';
        metricComparisons.textContent = '0';
        metricTime.innerHTML = '0.00 <span class="fs-6">μs</span>';
        metricStatus.textContent = '—';
        metricStatus.className = 'display-6 fw-bold font-mono';
        metricMatches.textContent = '0';
        stepExplanation.textContent = 'Click "Run Search" to begin algorithm execution and step-by-step visual trace.';
        matchedBookContainer.innerHTML = '<div class="text-muted text-center py-4"><i class="bi bi-journal-x fs-1 opacity-50 d-block mb-2"></i>No search executed yet. Matched record metadata will appear here.</div>';
        traceTableBody.innerHTML = '<tr><td colspan="4" class="text-center text-muted py-3">Trace logs will be recorded during search.</td></tr>';
        
        const allNodes = document.querySelectorAll('.search-card-node');
        allNodes.forEach(n => {
            n.className = 'search-card-node';
        });
    }
});

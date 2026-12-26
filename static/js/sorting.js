// Sorting Laboratory JavaScript
document.addEventListener("DOMContentLoaded", function () {
    let initialDataset = [];
    let currentBarsData = [];
    let sortSteps = [];
    let currentStepIndex = -1;
    let animInterval = null;
    let sortResultData = null;

    const barContainer = document.getElementById('array-bar-container');
    const preSortTable = document.getElementById('pre-sort-table-body');
    const postSortTable = document.getElementById('post-sort-table-body');
    const stepExplanation = document.getElementById('sort-step-explanation');

    const btnRun = document.getElementById('btn-run-sort');
    const btnReset = document.getElementById('btn-reset-sort');
    const btnShuffle = document.getElementById('btn-shuffle-sort');
    const btnPlay = document.getElementById('btn-anim-play');
    const btnPause = document.getElementById('btn-anim-pause');
    const btnStep = document.getElementById('btn-anim-step');
    const animSpeed = document.getElementById('anim-speed');
    const stepBadge = document.getElementById('step-counter-badge');

    const metricComps = document.getElementById('metric-sort-comps');
    const metricSwaps = document.getElementById('metric-sort-swaps');
    const metricTime = document.getElementById('metric-sort-time');
    const metricItems = document.getElementById('metric-sort-items');

    fetchBooks();

    function fetchBooks() {
        fetch('/api/books')
            .then(res => res.json())
            .then(books => {
                initialDataset = books;
                resetSortingState();
            })
            .catch(err => console.error("Error fetching books:", err));
    }

    function renderBars(items, activeIndices = [], activeType = '') {
        barContainer.innerHTML = '';
        if (!items || items.length === 0) return;

        const field = document.getElementById('sort-field').value;
        
        // Compute min and max for height scaling
        let numericVals = items.map(x => {
            const v = x[field];
            if (typeof v === 'number') return v;
            const strVal = String(v).trim();
            if (/^\d+$/.test(strVal)) return parseInt(strVal, 10);
            // Alphabetical rank based on char codes
            return strVal.charCodeAt(0) * 10 + (strVal.charCodeAt(1) || 0);
        });

        const minVal = Math.min(...numericVals);
        const maxVal = Math.max(...numericVals);
        const range = (maxVal - minVal) || 1;

        items.forEach((item, idx) => {
            const bar = document.createElement('div');
            bar.className = 'array-bar';
            bar.id = `bar-${idx}`;

            const rawVal = numericVals[idx];
            const heightPct = Math.max(15, Math.min(100, ((rawVal - minVal) / range) * 85 + 15));
            bar.style.height = `${heightPct}%`;

            if (activeIndices.includes(idx)) {
                if (activeType === 'compare') bar.classList.add('active-compare');
                else if (activeType === 'swap') bar.classList.add('active-swap');
                else if (activeType === 'sorted') bar.classList.add('active-sorted');
            }

            bar.innerHTML = `<span class="bar-tooltip-val">${item[field]}</span>`;
            bar.title = `[${idx}] ${item.title} (${item[field]})`;
            barContainer.appendChild(bar);
        });
    }

    function populateTable(tbody, books) {
        tbody.innerHTML = '';
        if (!books || books.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" class="text-center text-muted">No records.</td></tr>';
            return;
        }

        books.forEach((b, idx) => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td class="font-mono text-muted">[${idx}]</td>
                <td><span class="code-pill">${b.book_id}</span></td>
                <td class="fw-semibold text-white">${b.title}</td>
                <td class="text-secondary">${b.author}</td>
                <td class="font-mono">${b.year}</td>
            `;
            tbody.appendChild(tr);
        });
    }

    // Run sort
    btnRun.addEventListener('click', function () {
        const alg = document.getElementById('sort-algorithm').value;
        const field = document.getElementById('sort-field').value;
        const order = document.getElementById('sort-order').value;

        btnRun.disabled = true;
        btnRun.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Sorting...';

        fetch('/api/sort', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                algorithm: alg,
                field: field,
                order: order,
                record_steps: true
            })
        })
        .then(res => res.json())
        .then(data => {
            btnRun.disabled = false;
            btnRun.innerHTML = '<i class="bi bi-play-fill me-1"></i> Execute Sort';

            sortResultData = data;
            sortSteps = data.steps || [];
            currentStepIndex = -1;

            metricComps.textContent = data.comparisons;
            metricSwaps.textContent = data.swaps + (data.movements || 0);
            metricTime.innerHTML = `${data.execution_time_ms} <span class="fs-6">ms</span>`;
            metricItems.textContent = data.total_items;

            // Populate post sort table
            populateTable(postSortTable, data.sorted_data);

            if (sortSteps.length > 0) {
                btnPlay.disabled = false;
                btnStep.disabled = false;
                stepBadge.textContent = `Step: 0 / ${sortSteps.length}`;
                playAnimation();
            } else {
                renderBars(data.sorted_data, [], 'sorted');
                stepExplanation.textContent = `Sorted successfully in ${data.comparisons} comparisons.`;
            }
        })
        .catch(err => {
            btnRun.disabled = false;
            btnRun.innerHTML = '<i class="bi bi-play-fill me-1"></i> Execute Sort';
            console.error("Sorting error:", err);
            alert("Error running sort.");
        });
    });

    function applyStep(index) {
        if (index < 0 || index >= sortSteps.length) return;
        const step = sortSteps[index];
        stepBadge.textContent = `Step: ${index + 1} / ${sortSteps.length}`;

        const activeIndices = step.indices || [];
        const action = step.action; // 'compare', 'swap', 'shift', 'insert', 'partition'

        stepExplanation.textContent = `[${step.step_number}] Action: ${action.toUpperCase()} on indices [${activeIndices.join(', ')}] | Values: ${JSON.stringify(step.values || '')}`;

        // Re-render bars based on snapshot array_state or current items
        renderBars(initialDataset, activeIndices, action === 'swap' || action === 'shift' ? 'swap' : 'compare');

        // On final step, mark all bars sorted and trigger staggered emerald wave
        if (index === sortSteps.length - 1 && sortResultData) {
            renderBars(sortResultData.sorted_data, [], 'sorted');
            const allBars = document.querySelectorAll('.array-bar');
            allBars.forEach((b, k) => {
                b.classList.add('active-sorted');
                setTimeout(() => {
                    b.classList.add('sorted-wave');
                }, k * 40);
            });
            stepExplanation.innerHTML = `<i class="bi bi-check-circle-fill text-success me-1"></i> <strong>Sort complete!</strong> All elements in proper monotonic order (${sortResultData.comparisons} comparisons, ${sortResultData.swaps + (sortResultData.movements || 0)} movements).`;
        }
    }

    function playAnimation() {
        if (animInterval) clearInterval(animInterval);
        btnPlay.disabled = true;
        btnPause.disabled = false;

        const delay = parseInt(animSpeed.value, 10);
        animInterval = setInterval(() => {
            currentStepIndex++;
            if (currentStepIndex < sortSteps.length) {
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
        if (currentStepIndex < sortSteps.length) {
            applyStep(currentStepIndex);
        } else {
            currentStepIndex = sortSteps.length - 1;
        }
    });

    // Shuffle dataset locally for demonstration
    btnShuffle.addEventListener('click', function () {
        pauseAnimation();
        initialDataset = [...initialDataset].sort(() => Math.random() - 0.5);
        resetSortingState();
        stepExplanation.textContent = "Dataset randomly shuffled. Ready for sorting.";
    });

    btnReset.addEventListener('click', function () {
        fetchBooks();
    });

    function resetSortingState() {
        pauseAnimation();
        sortSteps = [];
        currentStepIndex = -1;
        btnPlay.disabled = true;
        btnPause.disabled = true;
        btnStep.disabled = true;
        stepBadge.textContent = 'Step: 0 / 0';
        metricComps.textContent = '0';
        metricSwaps.textContent = '0';
        metricTime.innerHTML = '0.00 <span class="fs-6">ms</span>';
        metricItems.textContent = initialDataset.length;
        stepExplanation.textContent = 'Select algorithm and click "Execute Sort" to begin.';
        
        populateTable(preSortTable, initialDataset);
        postSortTable.innerHTML = '<tr><td colspan="5" class="text-center text-muted py-3">Sorted sequence will be displayed here after execution.</td></tr>';
        renderBars(initialDataset);
    }
});

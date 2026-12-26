// Performance Analytics & Benchmarking Suite JavaScript
document.addEventListener("DOMContentLoaded", function () {
    let searchTimeChart, searchCompChart, sortTimeChart, sortCompChart;
    const btnRunAll = document.getElementById('btn-run-all-benchmarks');
    const statusBadge = document.getElementById('benchmark-status-badge');
    const tableBody = document.getElementById('benchmark-table-body');

    initEmptyCharts();
    // Auto-run initial benchmarks
    runBenchmarks();

    btnRunAll.addEventListener('click', runBenchmarks);

    function initEmptyCharts() {
        const defaultChartOptions = {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#f8fafc', font: { family: 'Outfit', size: 12 } }
                }
            },
            scales: {
                x: {
                    ticks: { color: '#94a3b8', font: { family: 'Outfit' } },
                    grid: { color: 'rgba(255, 255, 255, 0.05)' }
                },
                y: {
                    ticks: { color: '#94a3b8', font: { family: 'Outfit' } },
                    grid: { color: 'rgba(255, 255, 255, 0.05)' }
                }
            }
        };

        // 1. Search Time Chart
        const stCtx = document.getElementById('searchTimeChart').getContext('2d');
        searchTimeChart = new Chart(stCtx, {
            type: 'line',
            data: { labels: ['100', '500', '1000', '2000'], datasets: [] },
            options: defaultChartOptions
        });

        // 2. Search Comp Chart
        const scCtx = document.getElementById('searchCompChart').getContext('2d');
        searchCompChart = new Chart(scCtx, {
            type: 'line',
            data: { labels: ['100', '500', '1000', '2000'], datasets: [] },
            options: defaultChartOptions
        });

        // 3. Sort Time Chart
        const srtCtx = document.getElementById('sortTimeChart').getContext('2d');
        sortTimeChart = new Chart(srtCtx, {
            type: 'line',
            data: { labels: ['100', '500', '1000', '2000'], datasets: [] },
            options: defaultChartOptions
        });

        // 4. Sort Comp Chart
        const srcCtx = document.getElementById('sortCompChart').getContext('2d');
        sortCompChart = new Chart(srcCtx, {
            type: 'line',
            data: { labels: ['100', '500', '1000', '2000'], datasets: [] },
            options: defaultChartOptions
        });
    }

    function runBenchmarks() {
        btnRunAll.disabled = true;
        btnRunAll.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Measuring Empirical Benchmarks...';
        statusBadge.innerHTML = '<i class="bi bi-clock-history text-warning me-1"></i> Running real-time benchmarks...';

        Promise.all([
            fetch('/api/benchmark/search').then(r => r.json()),
            fetch('/api/benchmark/sorting').then(r => r.json())
        ])
        .then(([searchData, sortData]) => {
            btnRunAll.disabled = false;
            btnRunAll.innerHTML = '<i class="bi bi-play-circle-fill me-1"></i> Run Live Benchmarks Now';
            statusBadge.innerHTML = '<i class="bi bi-check-circle-fill text-success me-1"></i> Benchmarks updated successfully';

            updateSearchCharts(searchData);
            updateSortCharts(sortData);
            updateSummaryTable(searchData, sortData);
        })
        .catch(err => {
            btnRunAll.disabled = false;
            btnRunAll.innerHTML = '<i class="bi bi-play-circle-fill me-1"></i> Run Live Benchmarks Now';
            statusBadge.innerHTML = '<i class="bi bi-exclamation-triangle-fill text-danger me-1"></i> Benchmark measurement failed';
            console.error("Benchmark error:", err);
        });
    }

    function updateSearchCharts(data) {
        const labels = data.sizes.map(s => `n = ${s}`);

        // Search Times
        searchTimeChart.data.labels = labels;
        searchTimeChart.data.datasets = [
            {
                label: 'Linear Search (Average μs)',
                data: data.linear_search.avg_case_time_us,
                borderColor: '#f59e0b',
                backgroundColor: 'rgba(245, 158, 11, 0.2)',
                tension: 0.3,
                fill: false
            },
            {
                label: 'Binary Search (Average μs)',
                data: data.binary_search.avg_case_time_us,
                borderColor: '#06b6d4',
                backgroundColor: 'rgba(6, 182, 212, 0.2)',
                tension: 0.3,
                fill: false
            }
        ];
        searchTimeChart.update();

        // Search Comparisons
        searchCompChart.data.labels = labels;
        searchCompChart.data.datasets = [
            {
                label: 'Linear Search Comparisons',
                data: data.linear_search.avg_comparisons,
                borderColor: '#f43f5e',
                backgroundColor: 'rgba(244, 63, 94, 0.2)',
                tension: 0.3,
                fill: false
            },
            {
                label: 'Binary Search Comparisons',
                data: data.binary_search.avg_comparisons,
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.2)',
                tension: 0.3,
                fill: false
            }
        ];
        searchCompChart.update();
    }

    function updateSortCharts(data) {
        const labels = data.sizes.map(s => `n = ${s}`);
        const colors = {
            'Bubble Sort': '#f43f5e',
            'Selection Sort': '#f59e0b',
            'Insertion Sort': '#eab308',
            'Merge Sort': '#10b981',
            'Quick Sort': '#06b6d4'
        };

        const timeDatasets = [];
        const compDatasets = [];

        Object.keys(data.algorithms).forEach(alg => {
            const color = colors[alg] || '#6366f1';
            timeDatasets.push({
                label: alg,
                data: data.algorithms[alg].time_ms,
                borderColor: color,
                backgroundColor: color,
                tension: 0.3,
                fill: false
            });

            compDatasets.push({
                label: alg,
                data: data.algorithms[alg].comparisons,
                borderColor: color,
                backgroundColor: color,
                tension: 0.3,
                fill: false
            });
        });

        sortTimeChart.data.labels = labels;
        sortTimeChart.data.datasets = timeDatasets;
        sortTimeChart.update();

        sortCompChart.data.labels = labels;
        sortCompChart.data.datasets = compDatasets;
        sortCompChart.update();
    }

    function updateSummaryTable(searchData, sortData) {
        tableBody.innerHTML = '';

        // Search rows
        const lsRow = `
            <tr>
                <td class="fw-bold text-white"><i class="bi bi-search text-warning me-2"></i>Linear Search (Time)</td>
                <td class="font-mono">${searchData.linear_search.avg_case_time_us[0]} μs</td>
                <td class="font-mono">${searchData.linear_search.avg_case_time_us[1]} μs</td>
                <td class="font-mono">${searchData.linear_search.avg_case_time_us[2]} μs</td>
                <td class="font-mono">${searchData.linear_search.avg_case_time_us[3]} μs</td>
                <td><span class="badge bg-warning font-mono">Linear Growth ~O(n)</span></td>
            </tr>
            <tr>
                <td class="fw-bold text-white"><i class="bi bi-search text-cyan me-2"></i>Binary Search (Time)</td>
                <td class="font-mono text-cyan">${searchData.binary_search.avg_case_time_us[0]} μs</td>
                <td class="font-mono text-cyan">${searchData.binary_search.avg_case_time_us[1]} μs</td>
                <td class="font-mono text-cyan">${searchData.binary_search.avg_case_time_us[2]} μs</td>
                <td class="font-mono text-cyan">${searchData.binary_search.avg_case_time_us[3]} μs</td>
                <td><span class="badge bg-success font-mono">Logarithmic Growth ~O(log n)</span></td>
            </tr>
        `;
        tableBody.innerHTML += lsRow;

        // Sorting rows
        Object.keys(sortData.algorithms).forEach(alg => {
            const times = sortData.algorithms[alg].time_ms;
            let badge = alg.includes('Merge') || alg.includes('Quick') ? 
                '<span class="badge bg-success font-mono">Sub-quadratic ~O(n log n)</span>' : 
                '<span class="badge bg-danger font-mono">Quadratic ~O(n²)</span>';

            const tr = `
                <tr>
                    <td class="fw-bold text-white"><i class="bi bi-arrow-down-up text-primary-light me-2"></i>${alg} (Time)</td>
                    <td class="font-mono">${times[0]} ms</td>
                    <td class="font-mono">${times[1]} ms</td>
                    <td class="font-mono">${times[2]} ms</td>
                    <td class="font-mono">${times[3]} ms</td>
                    <td>${badge}</td>
                </tr>
            `;
            tableBody.innerHTML += tr;
        });
    }
});

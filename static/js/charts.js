/* ============================================
   EcoTracker - Chart.js Dashboard Charts
   ============================================ */

// Chart instances stored globally for updates
let trendChart = null;
let breakdownChart = null;
let travelChart = null;
let foodChart = null;
let energyChart = null;

// Color palette
const COLORS = {
    travel: {
        border: '#3b82f6',
        bg: 'rgba(59, 130, 246, 0.15)',
        bar: 'rgba(59, 130, 246, 0.7)',
    },
    food: {
        border: '#f59e0b',
        bg: 'rgba(245, 158, 11, 0.15)',
        bar: 'rgba(245, 158, 11, 0.7)',
    },
    energy: {
        border: '#8b5cf6',
        bg: 'rgba(139, 92, 246, 0.15)',
        bar: 'rgba(139, 92, 246, 0.7)',
    },
    total: {
        border: '#16a34a',
        bg: 'rgba(22, 163, 74, 0.15)',
    },
    pie: ['#3b82f6', '#f59e0b', '#8b5cf6'],
    pieBorder: ['#2563eb', '#d97706', '#7c3aed'],
};

// Default Chart.js settings
Chart.defaults.font.family = "'Inter', 'Segoe UI', sans-serif";
Chart.defaults.font.size = 12;
Chart.defaults.plugins.legend.labels.usePointStyle = true;

/**
 * Load chart data from API and render all charts.
 */
function loadChartData(period) {
    // Update active button styles
    document.querySelectorAll('.chart-period-btn').forEach(btn => {
        btn.classList.remove('bg-eco-100', 'text-eco-700');
        btn.classList.add('bg-gray-100', 'text-gray-600');
    });
    const activeBtn = document.getElementById(`btn-${period}`);
    if (activeBtn) {
        activeBtn.classList.remove('bg-gray-100', 'text-gray-600');
        activeBtn.classList.add('bg-eco-100', 'text-eco-700');
    }

    // Fetch data from API
    fetch(`/api/chart-data/?period=${period}`)
        .then(response => response.json())
        .then(data => {
            renderTrendChart(data);
            renderBreakdownChart(data.breakdown);
            renderCategoryChart('travelChart', data.travel, COLORS.travel, 'Travel CO₂');
            renderCategoryChart('foodChart', data.food, COLORS.food, 'Food CO₂');
            renderCategoryChart('energyChart', data.energy, COLORS.energy, 'Energy CO₂');
        })
        .catch(err => {
            console.error('Failed to load chart data:', err);
        });
}

/**
 * Render the main trend line chart.
 */
function renderTrendChart(data) {
    const ctx = document.getElementById('trendChart');
    if (!ctx) return;

    const labels = data.total.map(d => {
        const date = new Date(d.date);
        return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    });

    if (trendChart) trendChart.destroy();

    trendChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Total CO₂',
                    data: data.total.map(d => d.value),
                    borderColor: COLORS.total.border,
                    backgroundColor: COLORS.total.bg,
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4,
                    pointRadius: 4,
                    pointHoverRadius: 7,
                    pointBackgroundColor: COLORS.total.border,
                },
                {
                    label: 'Travel',
                    data: data.travel.map(d => d.value),
                    borderColor: COLORS.travel.border,
                    backgroundColor: 'transparent',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    tension: 0.4,
                    pointRadius: 2,
                    pointHoverRadius: 5,
                },
                {
                    label: 'Food',
                    data: data.food.map(d => d.value),
                    borderColor: COLORS.food.border,
                    backgroundColor: 'transparent',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    tension: 0.4,
                    pointRadius: 2,
                    pointHoverRadius: 5,
                },
                {
                    label: 'Energy',
                    data: data.energy.map(d => d.value),
                    borderColor: COLORS.energy.border,
                    backgroundColor: 'transparent',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    tension: 0.4,
                    pointRadius: 2,
                    pointHoverRadius: 5,
                },
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false,
            },
            plugins: {
                legend: {
                    position: 'top',
                    labels: { padding: 15 }
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    titleFont: { size: 13 },
                    bodyFont: { size: 12 },
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(context) {
                            return `${context.dataset.label}: ${context.parsed.y} kg CO₂`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: '#f3f4f6' },
                    ticks: {
                        callback: function(value) { return value + ' kg'; }
                    }
                },
                x: {
                    grid: { display: false },
                    ticks: { maxTicksLimit: 10 }
                }
            }
        }
    });
}

/**
 * Render the CO₂ breakdown pie/doughnut chart.
 */
function renderBreakdownChart(breakdown) {
    const ctx = document.getElementById('breakdownChart');
    if (!ctx) return;

    if (breakdownChart) breakdownChart.destroy();

    const total = breakdown.values.reduce((a, b) => a + b, 0);

    breakdownChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: breakdown.labels,
            datasets: [{
                data: breakdown.values,
                backgroundColor: COLORS.pie,
                borderColor: COLORS.pieBorder,
                borderWidth: 2,
                hoverOffset: 8,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '60%',
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { padding: 15 }
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(context) {
                            const value = context.parsed;
                            const pct = total > 0 ? ((value / total) * 100).toFixed(1) : 0;
                            return `${context.label}: ${value} kg CO₂ (${pct}%)`;
                        }
                    }
                }
            }
        },
        plugins: [{
            id: 'centerText',
            beforeDraw: function(chart) {
                const { width, height, ctx: drawCtx } = chart;
                drawCtx.restore();
                const fontSize = (height / 160).toFixed(2);
                drawCtx.font = `bold ${fontSize}em sans-serif`;
                drawCtx.textBaseline = 'middle';
                drawCtx.fillStyle = '#374151';
                const text = `${total.toFixed(1)}`;
                const textX = Math.round((width - drawCtx.measureText(text).width) / 2);
                const textY = height / 2 - 5;
                drawCtx.fillText(text, textX, textY);

                drawCtx.font = `${(fontSize * 0.45).toFixed(2)}em sans-serif`;
                drawCtx.fillStyle = '#9ca3af';
                const subText = 'kg CO₂';
                const subTextX = Math.round((width - drawCtx.measureText(subText).width) / 2);
                drawCtx.fillText(subText, subTextX, textY + 22);
                drawCtx.save();
            }
        }]
    });
}

/**
 * Render individual category bar chart.
 */
function renderCategoryChart(canvasId, data, colors, label) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    // Destroy existing chart on this canvas
    const existing = Chart.getChart(ctx);
    if (existing) existing.destroy();

    const labels = data.map(d => {
        const date = new Date(d.date);
        return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    });

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: label,
                data: data.map(d => d.value),
                backgroundColor: colors.bar,
                borderColor: colors.border,
                borderWidth: 1,
                borderRadius: 4,
                borderSkipped: false,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 10,
                    cornerRadius: 6,
                    callbacks: {
                        label: function(context) {
                            return `${context.parsed.y} kg CO₂`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: '#f3f4f6' },
                    ticks: {
                        callback: function(value) { return value + ' kg'; },
                        maxTicksLimit: 5,
                    }
                },
                x: {
                    grid: { display: false },
                    ticks: { maxTicksLimit: 7 }
                }
            }
        }
    });
}

<template>
    <nav class="navbar navbar-expand-lg bg-dark navbar-dark">
        <div class="container-fluid my-2" style="margin-left: 20rem;">
            <a class="navbar-brand" href="/admin_dashboard">🚗ParkEase</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false"
                aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <div class="navbar-nav me-auto mb-2 mb-lg-0">
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="/admin_dashboard">Home</a>
                    </div>
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="/users_data">Users</a>
                    </div>
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="/admin_summary">Summary</a>
                    </div>
                </div>

                <div class=" d-flex" style="margin-right: 20rem;">
                    <a class="btn btn-outline-light" aria-current="page" @click="logout">Logout</a>
                </div>

            </div>
        </div>
    </nav>
    <div class="container mt-5">
        <h2 class="text-center mb-4">Parking Summary</h2>
        <div v-if="summaryData && summaryData.length">
            <canvas ref="summaryChartCanvas"></canvas>
        </div>
        <div v-else class="text-muted text-center">No data to show.</div>
    </div>
</template>

<script>
import {
    Chart,
    BarController,
    BarElement,
    CategoryScale,
    LinearScale,
    Tooltip,
    Legend,
} from 'chart.js';

Chart.register(
    BarController,
    BarElement,
    CategoryScale,
    LinearScale,
    Tooltip,
    Legend
);

export default {
    name: "AdminSummary",
    data() {
        return {
            summaryData: [],
        };
    },
    mounted() {
        this.fetchSummary();
    },
    methods: {
        async fetchSummary() {
            try {
                const response = await fetch("/api/parking_summary", {
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();

                if (!response.ok) {
                    console.error(result.message || "Failed to load summary.");
                } else {
                    this.summaryData = result;
                    this.$nextTick(() => {
                        this.renderChart();
                    });
                }
            } catch (err) {
                console.error("Fetch error:", err);
            }
        },
        renderChart() {
            const canvas = this.$refs.summaryChartCanvas;
            if (!canvas) {
                console.error("Canvas not found");
                return;
            }

            const ctx = canvas.getContext("2d");

            new Chart(ctx, {
                type: "bar",
                data: {
                    labels: this.summaryData.map(lot => lot.location),
                    datasets: [
                        {
                            label: "Occupied",
                            data: this.summaryData.map(lot => lot.occupied),
                            backgroundColor: "#dc3545",
                        },
                        {
                            label: "Available",
                            data: this.summaryData.map(lot => lot.available),
                            backgroundColor: "#28a745",
                        },
                    ],
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { position: "top" },
                    },
                },
            });
        },
    },
};

</script>

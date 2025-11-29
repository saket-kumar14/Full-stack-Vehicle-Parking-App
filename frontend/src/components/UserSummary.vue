<template>
    <nav class="navbar navbar-expand-lg bg-dark navbar-dark">
        <div class="container-fluid my-2" style="margin-left: 20rem;">
            <a class="navbar-brand" href="/user_dashboard">🚗ParkEase</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false"
                aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <div class="navbar-nav me-auto mb-2 mb-lg-0">
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="/user_dashboard">Home</a>
                    </div>
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="/user_summary">Summary</a>
                    </div>
                    <button class="nav-link btn btn-link text-white ms-5" @click="exportData">
                        Export Data
                    </button>

                </div>

                <div class=" d-flex" style="margin-right: 20rem;">
                    <a class="btn btn-outline-light" aria-current="page" @click="logout">Logout</a>
                </div>

            </div>
        </div>
    </nav>
    <div class="container mt-5" style="padding-top: 5rem;">
        <h2 class="text-center mb-5">Your Reservation Summary</h2>
        <div v-if="errorMessage" class="text-danger text-center">{{ errorMessage }}</div>
        <canvas id="userUsageChart" height="120"></canvas>
        <hr class="mt-5 mb-5" style="padding-top: 5rem;" />
        <h2 class="text-center mt-5 mb-4">Your Cost Summary</h2>
        <canvas id="userCostChart" height="120"></canvas>
    </div>
</template>

<script>
import Chart from 'chart.js/auto';

export default {
    name: 'UserSummary',
    data() {
        return {
            errorMessage: '',
        };
    },
    mounted() {
        this.fetchUserSummary();
    },
    methods: {
        
        async fetchUserSummary() {
            try {
                const response = await fetch('/api/user_summary', {
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem('token')}`,
                    },
                });
                const result = await response.json();

                if (!response.ok) {
                    this.errorMessage = result.message || 'Unable to fetch summary.';
                    return;
                }

                this.renderChart(result);
            } catch {
                this.errorMessage = 'Error fetching summary data.';
            }
        },
        renderChart(data) {
            const dates = Object.keys(data.usage_per_day);
            const usage = Object.values(data.usage_per_day);
            const cost = Object.values(data.cost_per_day);

            new Chart(document.getElementById("userUsageChart").getContext("2d"), {
                type: "bar",
                data: {
                    labels: dates,
                    datasets: [{
                        label: "Reservations",
                        backgroundColor: "#42a5f5",
                        data: usage
                    }]
                }
            });

            new Chart(document.getElementById("userCostChart").getContext("2d"), {
                type: "bar",
                data: {
                    labels: dates,
                    datasets: [{
                        label: "Total Cost (₹)",
                        backgroundColor: "#66bb6a",
                        data: cost
                    }]
                }
            });
        }
    }
}
</script>

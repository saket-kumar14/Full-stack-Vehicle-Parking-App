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
    <div class="container my-5">

        <div v-if="errorMessage" class="text-danger text-center">{{ errorMessage }}</div>
        <div v-if="successMessage" class="text-success text-center">{{ successMessage }}</div>

        <div class="row justify-content-center">
            <div class="col-md-6">
                <label for="lotSelect" class="form-label">Select Parking Lot</label>
                <select v-model="selectedLotId" class="form-select mb-3" id="lotSelect">
                    <option disabled value="">Choose a lot</option>
                    <option v-for="lot in parkingLots" :key="lot.id" :value="lot.id">
                        {{ lot.prime_location_name }} (Capacity: {{ lot.capacity }})
                    </option>
                </select>
                <div class="mb-3">
                    <label for="vehicleNumber" class="form-label">Vehicle Number</label>
                    <input type="text" v-model="vehicleNumber" class="form-control" id="vehicleNumber" required />
                </div>
                <button class="btn btn-primary w-100" @click="reserveSpot" :disabled="!selectedLotId">
                    Reserve Spot
                </button>
            </div>
        </div>
        <h4 class="text-center mb-3 mt-5">Your Active Reservations</h4>
        <div v-if="reservations.length" class="mt-4">
            <div class="row row-cols-1 row-cols-md-2 g-4">
                <div v-for="res in reservations.filter(r => !r.leaving_timestamp)" :key="res.id" class="col-md-4 mb-5">
                    <div class="card shadow-sm mx-auto">
                        <div class="card-body">
                            <h5 class="card-title">Spot ID: {{ res.spot_id }}</h5>
                            <p class="card-text">
                                Vehicle Number : {{ res.vehicle_number }}<br />
                                Status: <strong>{{ res.status || "Not Available" }}</strong><br />
                                Parked In: {{ formatTime(res.parking_timestamp) }}<br />
                                Parked Out: {{ formatTime(res.leaving_timestamp) }}
                            </p>
                            <div class="d-flex justify-content-between">
                                <button class="btn btn-success me-2" @click="markStatus(res.id, 'O')"
                                    :disabled="res.status === 'O'">
                                    Mark as Occupied
                                </button>
                                <button class="btn btn-warning" @click="markStatus(res.id, 'A')"
                                    :disabled="res.status === 'A'">
                                    Release Spot
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <hr />

            <h4 class="text-center mb-3 mt-5">Your Past Reservations</h4>
            <div class="row row-cols-1 row-cols-md-2 g-4">
                <div v-for="res in reservations.filter(r => r.leaving_timestamp)" :key="res.id" class="col-md-4 mb-5">
                    <div class="card shadow-sm mx-auto">
                        <div class="card-body">
                            <h5 class="card-title">Spot ID: {{ res.spot_id }}</h5>
                            <p class="card-text">
                                Vehicle Number : {{ res.vehicle_number }}<br />
                                Parked In: {{ formatTime(res.parking_timestamp) }}<br />
                                Parked Out: {{ formatTime(res.leaving_timestamp) }}<br />
                                Parking Cost: {{ res.parking_cost }}
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </div>

    </div>
</template>

<script>
export default {
    name: "UserDashboard",
    data() {
        return {
            parkingLots: [],
            reservations: [],
            vehicleNumber: "",
            selectedLotId: "",
            selectedSpotId: null,
            successMessage: "",
            errorMessage: "",
        };
    },

    // async created() {


    // },
    async mounted() {
        await this.fetchLots();
        await this.fetchReservations();
    },
    watch: {
        selectedLotId(newVal) {
            if (newVal) {
                this.fetchAvailableSpot(newVal);
            }
        },

    },

    methods: {
        async logout() {
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/login");
        },
        async exportData() {
            try {
                const response = await fetch("/api/reservation/export", {
                    method: "GET",
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();
                if (!response.ok) {
                    this.errorMessage = result.message || "Unable to export data.";
                } else {
                    alert(result.message || "Data exported successfully.");
                }
            } catch {
                this.errorMessage = "Error exporting data.";
            }
        },
        async fetchLots() {
            try {
                const response = await fetch("/api/parking_lot", {
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();
                // console.log(result);
                if (!response.ok) {
                    this.errorMessage = result.message || "Unable to fetch parking lots.";
                } else {
                    this.parkingLots = result;
                }
            } catch {
                this.errorMessage = "An error occurred.";
            }
        },
        async fetchReservations() {
            try {
                const response = await fetch("/api/reservation", {
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();
                // console.log(result);
                if (response.ok) {
                    this.reservations = result;
                } else {
                    this.errorMessage = result.message || "Unable to fetch reservations.";
                }
            } catch {
                this.errorMessage = "An error occurred.";
            }
        },
        async fetchAvailableSpot(lotId) {
            try {
                const response = await fetch(`/api/parking_lot/${lotId}/spots`, {
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const spots = await response.json();
                const availableSpot = spots.find(s => s.status === 'A');
                if (availableSpot) {
                    this.selectedSpotId = availableSpot.id;
                } else {
                    this.selectedSpotId = null;
                    this.errorMessage = "No available spots in selected lot.";
                }
            } catch {
                this.errorMessage = "Failed to load available spots.";
            }
        },
        async reserveSpot() {
            this.errorMessage = "";
            this.successMessage = "";

            if (!this.selectedSpotId || !this.vehicleNumber) {
                this.errorMessage = "Please select a parking lot and enter vehicle number.";
                return;
            }

            try {
                const response = await fetch("/api/reservation", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                    body: JSON.stringify({
                        spot_id: this.selectedSpotId,
                        vehicle_number: this.vehicleNumber,
                    }),
                });

                const result = await response.json();

                if (response.ok) {
                    this.successMessage = "Spot reserved successfully!";
                    await this.fetchReservations();
                } else {
                    this.errorMessage = result.message || "Reservation failed.";
                }
            } catch {
                this.errorMessage = "Network error while reserving.";
            }
        },
        async markStatus(reservationId, status) {
            this.successMessage = "";
            this.errorMessage = "";
            try {
                const response = await fetch(`/api/reservation/${reservationId}`, {
                    method: "PATCH",
                    headers: {
                        "Content-Type": "application/json",
                        "Authorization": `Bearer ${localStorage.getItem("token")}`,
                    },
                    body: JSON.stringify({ status }),
                });
                const result = await response.json();
                console.log("API /api/reservation response:", result);
                if (!response.ok) {
                    this.errorMessage = result.message || "Update failed.";
                } else {
                    this.successMessage = result.message || "Status updated successfully.";
                    await this.fetchReservations();
                }
            } catch {
                this.errorMessage = "Error updating status.";
            }
        },
        formatTime(timeStr) {
            if (!timeStr) return "-";
            const d = new Date(timeStr);
            return d.toLocaleString();
        },
    },
};
</script>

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
    <div v-if="errorMessage" class="text-danger mb-3">{{ errorMessage }}</div>
    <div class="container mt-5 d-flex justify-content-center">
        <h1 class="text-center mb-4">Welcome Admin</h1>
    </div>
    <div class="container mt-5">
        <div class="d-flex justify-content-center">
            <h4 class="mb-4">All Parking Lots</h4>
            <div class="ms-auto">
                <router-link to ="/create_parking_lot" class="btn btn-outline-success me-2" >
                    Add Parking Lot
                </router-link>
            </div>
        </div>
        <div v-if="parkingLots.length === 0" class="text-muted text-center">
            No parking lots available.
        </div>

        <div v-else class="row g-4 justify-content-center mb-5">
            <div v-for="lot in parkingLots" :key="lot.id" class="col-12 col-md-6 col-lg-4">
                <div class="card h-100 shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">{{ lot.prime_location_name }}</h5>
                        <p class="card-text">
                            Lot ID: # {{ lot.id }}<br />
                            Address: {{ lot.address }}<br />
                            Pincode: {{ lot.pincode }}<br />
                            Capacity: {{ lot.capacity }}<br />
                            Price: ₹{{ lot.price }} / hour
                        </p>
                        <router-link :to="{ name: 'spot_details', params: { id: lot.id } }" class="btn btn-outline-primary w-100 mb-2">
                            View Spots
                        </router-link>

                        <div class="d-flex justify-content-between">
                            <button class="btn btn-outline-secondary me-2 flex-grow-1" @click="goToLot(lot.id)">
                                Edit
                            </button>
                            <button class="btn btn-outline-danger flex-grow-1" data-bs-toggle="modal" 
                                    data-bs-target="#confirmDelete" @click="prepareDelete(lot.id)">
                                Delete
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- Modal for deleting lots -->
        <div class="modal fade" id="confirmDelete" tabindex="-1" aria-labelledby="confirmDeleteLabel" aria-hidden="true">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h5 class="modal-title" id="confirmDeleteLabel">Confirm Delete</h5>
                        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                    </div>
                    <div class="modal-body">
                        Are you sure you want to delete this lot?
                    </div>
                    <div class="modal-footer">
                        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
                        <button type="button" class="btn btn-danger" @click="deleteLotConfirmed" data-bs-dismiss="modal">Delete</button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: "AdminDashboard",
    data() {
        return {
            parkingLots: [],
            errorMessage: null,
            lotIdToDelete: null,
        }
    },
    methods: {
        async logout() {
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/login");
        },
        async fetchParkingLots() {
            this.errorMessage = null;
            try {
                const response = await fetch("/api/parking_lot", {
                    method: "GET",
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();
                if (!response.ok) {
                    console.error(result.message || "Failed to load parking lots.");
                } else {
                    this.parkingLots = result;
                }
            } catch (err) {
                this.errorMessage = "An error occurred.";
            }
        },
        goToLot(lotId) {
            this.$router.push(`/edit_parking_lot/${lotId}`);
        },
        prepareDelete(lotId) {
            this.lotIdToDelete = lotId;
        },
        async deleteLotConfirmed() {
            if (!this.lotIdToDelete) return;
            try {
                const response = await fetch(`/api/parking_lot/${this.lotIdToDelete}`, {
                    method: "DELETE",
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();
                if (!response.ok) {
                    console.error(result.message || "Failed to delete lot.");
                } else {
                    this.errorMessage = null;
                    this.fetchParkingLots();

                    const modal = bootstrap.Modal.getInstance(
                        document.getElementById("confirmDelete")
                    );
                    if (modal) modal.hide();
                }
            } catch (error) {
                this.errorMessage = "An error occurred while deleting the lot.";
            } 
            this.lotIdToDelete = null;
        },
    },
    mounted() {
        this.fetchParkingLots();
    },
};
</script>

<style scoped>
.card:hover {
    box-shadow: 0 0 0.4rem rgba(0, 0, 0, 0.3);
    transform: scale(1.02);
    transition: 0.3s ease;
}
</style>
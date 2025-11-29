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
        <h1 class="text-center mb-4">Users Data</h1>
    </div>
    <div class="container mt-5">
        <div v-if="userData.length === 0" class="text-muted text-center">
            No User Data available.
        </div>

        <div v-else class="row g-4 justify-content-center mb-5">
            <div v-for="user in userData" :key="user.id" class="col-12 col-md-6 col-lg-4">
                <div class="card h-100 shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">{{ user.name }}</h5>
                        <p class="card-text">
                            Use ID: # {{ user.id }}<br />
                            email: {{ user.email }}<br />
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: "UserData",
    data() {
        return {
            userData: [],
            errorMessage: null,
        };
    },
    methods: {
        async logout() {
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/login");
        },
        async fetchUserData() {
            this.errorMessage = null;
            try {
                const response = await fetch("/api/users", {
                    method: "GET",
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem("token")}`,
                    },
                });
                const result = await response.json();
                // console.log("API /api/users response:", result);
                if (!response.ok) {
                    console.error(result.message || "Failed to load user data.");
                } else {
                    this.userData = result;
                }
            } catch (err) {
                this.errorMessage = "An error occurred.";
            }
        },
    },
    mounted() {
        this.fetchUserData();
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
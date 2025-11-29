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
                        <a class="nav-link active" aria-current="page" href="#">Users</a>
                    </div>
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="#">Summary</a>
                    </div>
                </div>

                <div class=" d-flex" style="margin-right: 20rem;">
                    <a class="btn btn-outline-light" aria-current="page" @click="logout">Logout</a>
                </div>

            </div>
        </div>
    </nav>


    <div class="container mt-5" style="max-width: 30rem;">
        <div class="card shadow p-4">
            <h2 class="mb-4 text-center">Edit Parking Lot</h2>
            <form @submit.prevent="editLot">
                <div v-if="errorMessage" class="text-danger mb-3">{{ errorMessage }}</div>
                <div class="mb-3">
                    <label for="prime_location_name" class="form-label">Prime Location Name</label>
                    <input type="text" v-model="prime_location_name" class="form-control" id="prime_location_name" required />
                </div>

                <div class="mb-3">
                    <label for="address" class="form-label">Address</label>
                    <input type="text" v-model="address" class="form-control" id="address" required />
                </div>
                <div class="mb-3">
                    <label for="pincode" class="form-label">Pincode</label>
                    <input type="text" v-model="pincode" class="form-control" id="pincode" required />
                </div>
                <div class="mb-3">
                    <label for="capacity" class="form-label">Capacity</label>
                    <input type="text" v-model="capacity" class="form-control" id="capacity" required />
                </div>
                <div class="mb-3">
                    <label for="price" class="form-label">Price per hour</label>
                    <input type="number" v-model="price" class="form-control" id="price" required />
                </div>

                <button type="submit" class="btn btn-success w-100">Confirm</button>
            </form>

        </div>
    </div>
</template>





<script>
export default {
    data() {
        return {
            prime_location_name: '',
            address: '',
            pincode: '',
            capacity: '',
            price: '',
            errorMessage: null,
            parking_lot_id: null,
        };
    },
    async created() {
        const parking_lot_id = this.$route.params.id;
        await this.fetchLotData(parking_lot_id);
    },
    methods: {
        async logout() {
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/login"); 
        },
        async fetchLotData(parking_lot_id) {
            try {
                const response = await fetch(`/api/parking_lot/${parking_lot_id}`, {
                    headers: {
                        'Authorization': `Bearer ${localStorage.getItem('token')}`,
                    },
                });
                const result = await response.json();
                if (!response.ok) {
                    this.errorMessage = result.message || 'Something went wrong';
                } else {
                    this.prime_location_name = result.prime_location_name;
                    this.address = result.address;
                    this.pincode = result.pincode;
                    this.capacity = result.capacity;
                    this.price = result.price;
                }
            } catch (error) {
                this.errorMessage = 'An error occurred';
            }
        },   
        async editLot() {
            const parking_lot_id = this.$route.params.id;
            const payload = {
                prime_location_name: this.prime_location_name,
                address: this.address,
                pincode: this.pincode,
                capacity: this.capacity,
                price: this.price,
            };
            try {
                const response = await fetch(`/api/parking_lot/${parking_lot_id}`, {
                    method: 'PUT',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': `Bearer ${localStorage.getItem('token')}`,
                    },
                    body: JSON.stringify(payload),
                });
                const result = await response.json();
                if (!response.ok) {
                    this.errorMessage = result.message || 'Something went wrong';
                } else {
                    alert(result.message);
                    this.$router.push('/admin_dashboard');
                }
            } catch (error) {
                this.errorMessage = 'An error occurred';
            }
        },
    },
};
</script>

<template>
    <nav class="navbar navbar-expand-lg bg-dark navbar-dark">
        <div class="container-fluid my-2" style="margin-left: 20rem;">
            <a class="navbar-brand" href="/">🚗ParkEase</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false"
                aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <div class="navbar-nav me-auto mb-2 mb-lg-0">
                    <div class="nav-item ms-5">
                        <a class="nav-link active" aria-current="page" href="/">Home</a>
                    </div>
                </div>

                <div class=" d-flex" style="margin-right: 20rem;">
                    <router-link to="/login" class="btn btn-outline-light">Login</router-link>
                </div>

            </div>
        </div>
    </nav>
    <div class="container mt-5" style="max-width: 30rem;">
        <div class="card shadow p-4">
            <h2 class="mb-4 text-center">SignUp to ParkEase</h2>
            <form @submit.prevent="handleSignup">
                <div v-if="errorMessage" class="text-danger mb-3">{{ errorMessage }}</div>
                
                <div class="mb-3">
                    <label for="email" class="form-label">Email address</label>
                    <input type="email" v-model="email" class="form-control" id="email" required />
                </div>

                <div class="mb-3">
                    <label for="password" class="form-label">Password</label>
                    <input type="password" v-model="password" class="form-control" id="password" required />
                </div>

                <div class="mb-3">
                    <label for="name" class="form-label">Name</label>
                    <input type="name" v-model="name" class="form-control" id="name" required />
                </div>

                <button type="submit" class="btn btn-primary w-100">SignUp</button>
            </form>

            <div class="mt-3 text-center">
                <router-link to="/login" class="text-decoration-none">Already have an account? Login</router-link>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    data() {
        return {
            email: '',
            password: '',
            name: '',
            errorMessage: null,
            
        };
    },
    methods: {
        async handleSignup() {
            this.errorMessage = null;
            
            const payload = {
                email: this.email,
                password: this.password,
                name: this.name,
            };
            try {
                const response = await fetch('/api/signup', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(payload),
                });
                const result = await response.json();
                if (!response.ok) {
                    this.errorMessage = result.message || 'Something went wrong';
                } else {
                    alert(result.message);
                    this.$router.push('/');
                }
            } catch (error) {
                this.errorMessage = 'An error occurred';
            }
        },
    },
};
</script>

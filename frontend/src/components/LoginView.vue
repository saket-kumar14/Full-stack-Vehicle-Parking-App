<template>
  <nav class="navbar navbar-expand-lg bg-dark navbar-dark">
    <div class="container-fluid my-2" style="margin-left: 20rem;">
      <a class="navbar-brand" href="/">🚗ParkEase</a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent"
        aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarSupportedContent">
        <div class="navbar-nav me-auto mb-2 mb-lg-0">
          <div class="nav-item ms-5">
            <a class="nav-link active" aria-current="page" href="/">Home</a>
          </div>
        </div>

        <div class=" d-flex " style="margin-right: 20rem;">
          <router-link to="/signup" class="btn btn-outline-light me-2">Signup</router-link>
        </div>

      </div>
    </div>
  </nav>
  <div class="container mt-5" style="max-width: 30rem;">
    <div class="card shadow p-4">
      <h2 class="mb-4 text-center">Login to ParkEase</h2>
      <form @submit.prevent="handleLogin">
        <div v-if="errorMessage" class="text-danger mb-3">{{ errorMessage }}</div>
        <div class="mb-3">
          <label for="email" class="form-label">Email address</label>
          <input type="email" v-model="email" class="form-control" id="email" required />
        </div>

        <div class="mb-3">
          <label for="password" class="form-label">Password</label>
          <input type="password" v-model="password" class="form-control" id="password" required />
        </div>

        <button type="submit" class="btn btn-primary w-100">Login</button>
      </form>

      <div class="mt-3 text-center">
        <router-link to="/signup" class="text-decoration-none">Don't have an account? Sign up</router-link>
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
      errorMessage: null,
    };
  },
  methods: {
    async handleLogin() {
      this.errorMessage = null;
      const payload = {
        email: this.email,
        password: this.password,
      };
      try {
        const response = await fetch('/api/login', {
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
          localStorage.setItem('token', result.token);
          localStorage.setItem('role', result.role);

          if (result.role === 'admin') {
            this.$router.push('/admin_dashboard');
          } else {
            this.$router.push('/user_dashboard');
          }
        }
      } catch (error) {
        this.errorMessage = 'An error occurred';
      }
    },
  },
};
</script>

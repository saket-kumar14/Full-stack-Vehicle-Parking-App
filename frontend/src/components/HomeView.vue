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

                </div>
                <div class=" d-flex" style="margin-right: 20rem;">
                    <router-link to="/signup" class="btn btn-outline-light me-2">Signup</router-link>
                    <router-link to="/login" class="btn btn-outline-light">Login</router-link>
                </div>




            </div>
        </div>
    </nav>
    <div class="d-flex flex-column justify-content-center align-items-center" style="margin-top: 12rem;">
        <h1>Welcome to Vehicle Parking App</h1>
        <div class="d-flex justify-content-center align-items-center" style="font-size: 24rem;">
            🚗
        </div>
    </div>
    
</template>



<script>
export default {
    name: 'HomeView',
};
</script>

<template>
  <nav class="navbar navbar-expand-lg bg-dark navbar-dark">
    <div class="container-fluid my-2" style="margin-left: 20rem">
      <a class="navbar-brand" href="/admin_dashboard">🚗ParkEase</a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent"
        aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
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

        <div class="d-flex" style="margin-right: 20rem">
          <a class="btn btn-outline-light" aria-current="page" @click="logout">Logout</a>
        </div>
      </div>
    </div>
  </nav>
  <div class="container mt-5">
    <h2 class="text-center">Spot Details for Lot #{{ $route.params.id }}</h2>
    <hr class="mb-5 pb-5" />

    <div v-if="errorMessage" class="text-danger text-center">{{ errorMessage }}</div>

    <div class="row g-3 justify-content-center">
      <div v-for="spot in spots" :key="spot.id" class="col-2">
        <div class="card text-center mb-5 pb-5" :class="spot.status === 'A' ? 'border-success' : 'border-danger'">
          <div class="card-body py-3">
            <h5 class="card-title">Spot {{ spot.id }}</h5>
            <span class="badge" :class="spot.status === 'A' ? 'bg-success' : 'bg-danger'">
              {{ spot.status }}
            </span>
          </div>
          <div class="d-flex justify-content-end px-3">
            <button class="btn btn-outline-secondary me-2 flex-grow-1" @click="viewDetails(spot)" 
              :disabled="spot.status === 'A'">
              Details
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
  <!-- Modal for viewing details of occupant -->
  <div class="modal fade" id="spotDetailsModal" tabindex="-1" aria-labelledby="spotDetailsModalLabel" aria-hidden="true">
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title" id="spotDetailsModalLabel">Spot Occupant Details</h5>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div v-if="selectedSpot" class="modal-body">
          <p>Spot ID: {{ selectedSpot.id }}</p>
          <p>Lot ID: {{ selectedSpot.lot_id }}</p>
          <p>Status: {{ selectedSpot.status }}</p>
          <p v-if="selectedSpot.name">Name : {{ selectedSpot.name }}</p>
          <p v-if="selectedSpot.vehicle_number">Vehicle Number: {{ selectedSpot.vehicle_number }}</p>
          <p v-if="selectedSpot.parking_timestamp">Parking Timestamp: {{ formatTime(selectedSpot.parking_timestamp) }}</p>
          <p v-if="selectedSpot.leaving_timestamp">Leaving Timestamp: {{ formatTime(selectedSpot.leaving_timestamp) }}</p>
          <p v-if="selectedSpot.parking_cost">Estimated Parking Cost: {{ selectedSpot.parking_cost }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "SpotDetails",
  data() {
    return {
      spots: [],
      selectedSpot: null,
      errorMessage: null,
    };
  },
  mounted() {
    const lotId = this.$route.params.id;
    this.fetchSpots(lotId);
  },
  methods: {
    viewDetails(spot) {
      this.selectedSpot = spot;

      const modal = new bootstrap.Modal(
        document.getElementById("spotDetailsModal")
      );
      modal.show();
    },
    async fetchSpots(lotId) {
      try {
        const response = await fetch(`/api/parking_lot/${lotId}/spots`, {
          headers: {
            Authorization: `Bearer ${localStorage.getItem("token")}`,
          },
        });
        const result = await response.json();
        if (response.ok) {
          this.spots = result;
        } else {
          this.errorMessage = result.message || "Failed to load spots.";
        }
      } catch {
        this.errorMessage = "Error loading spots.";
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

<style scoped>
.card {
  cursor: default;
  transition: transform 0.2s ease;
}

.card:hover {
  transform: scale(1.05);
}
</style>

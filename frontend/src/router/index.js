import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '@/components/HomeView.vue'
import LoginView from '@/components/LoginView.vue'
import SignupView from '@/components/SignupView.vue'
import AdminDashboard from '@/components/AdminDashboard.vue'
import CreateParkingLot from '@/components/CreateParkingLot.vue'
import EditParkingLot from '@/components/EditParkingLot.vue'
import UsersData from '@/components/UsersData.vue'
import SpotDetails from '@/components/SpotDetails.vue'
import UserDashboard from '@/components/UserDashboard.vue'
import AdminSummary from '@/components/AdminSummary.vue'
import UserSummary from '@/components/UserSummary.vue'


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView,
    },
    {
      path: '/signup',
      name:'signup',
      component: SignupView
    },
    {
      path: '/admin_dashboard',
      name:'admin_dashboard',
      component: AdminDashboard
    },
    {
      path: '/create_parking_lot',
      name:'create_parking_lot',
      component: CreateParkingLot
    },
    {
      path: '/edit_parking_lot/:id',
      name:'edit_parking_lot',
      component: EditParkingLot
    },
    {
      path: '/users_data',
      name:'users_data',
      component: UsersData
    },
    {
      path: '/spot_details/:id',
      name:'spot_details',
      component: SpotDetails
    },
    {
      path: '/user_dashboard',
      name:'user_dashboard',
      component: UserDashboard
    },
    {
      path: '/admin_summary',
      name: 'AdminSummary',
      component: AdminSummary
    },
    {
      path: '/user_summary',
      name: 'UserSummary',
      component: UserSummary,
    },
  ],
})

export default router 

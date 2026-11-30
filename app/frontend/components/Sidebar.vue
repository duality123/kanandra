<template>
  <div
    class="d-flex flex-column fixed-top flex-shrink-0 text-white bg-light sidenav"
    :style="`width:${width}; height:${height};`"
    id="sidebar"
  >

    <ul class="nav nav-pills flex-column mb-auto text-white">

      <!-- DASHBOARD -->
      <li
        class="nav-item"
        :class="[route.path.split('/')[2] == 'dashboard' ? 'active' : '']"
      >
        <NuxtLink
          :to="`/admin/dashboard`"
          class="nav-link"
          aria-current="page"
          href="#"
        >
          <font-awesome-icon
            :icon="['fas', 'gauge']"
            class="me-3"
          />
          Dashboard
        </NuxtLink>
      </li>


      <!-- UNITS -->
      <li
        class="nav-item"
        :class="[route.path.split('/')[2] == 'units' ? 'active' : '']"
      >
        <NuxtLink
          :to="`/admin/units?page=1`"
          class="nav-link"
          aria-current="page"
          href="#"
        >
          <font-awesome-icon
            :icon="[ 'fas', 'scale-balanced']"
            class="me-3"
          />
          Units
        </NuxtLink>
      </li>


      <!-- PENCACAHAN -->
      <li
        class="nav-item"
        :class="[route.path.split('/')[2] == 'pencacahan' ? 'active' : '']"
      >
        <NuxtLink
          :to="`/admin/pencacahan?page=1`"
          class="nav-link"
          aria-current="page"
          href="#"
        >
          <font-awesome-icon
            :icon="['fas', 'scale-balanced']"
            class="me-3"
          />
          Pencacahan
        </NuxtLink>
      </li>


      <!-- LOGOUT -->
      <li class="nav-item">

        <button
          @click="logout"
          class="nav-link"
          aria-current="page"
          href="#"
        >
          <font-awesome-icon
            :icon="['fas', 'right-from-bracket']"
            class="me-3"
          />
          Logout
        </button>

      </li>

    </ul>

  </div>
</template>
<script>
import { userStore }  from "~/stores/user";
export default{
  data(){
      return{
        user:userStore(),
        route:useRoute()
      }
  },
  created(){
    this.user.getUserData()
  },
  methods:{
    async logout(){
      userStore().logout()
      await navigateTo('/admin/login')
    },
  },
  props:{
    minimize:Boolean,
    width:String,
    height:String
  },
  computed:{
    minimizeSide(){
      return this.minimize
    }
  }
}
</script>
<style scoped>
#sidebar{
  margin-top: 6rem;
}
.active{
  background-color:#e2f5ce!important;
  color: rgb(37, 36, 36)!important;
  width: 210px;
}

.active a{
      color: rgb(37, 36, 36)!important;
      font-size: 15px;
    
    }
button{
  color: #1a0f0f;
}
a{
  color: #818181;
}
.sidenav button:hover {
  color: black;
}

@media (max-width: 580px) {
  #sidebar{
    display: none !important;
}
    }
</style>
<style>
.collapse-style{
  width: 10vh; 
  height:100vh;
}
.expand-style{
  width: 40vh; 
  height:100vh;
}
</style>
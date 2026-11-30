<template>
    <head>
      <meta charset="utf-8">
    <meta property="og:title" content="Farmspices Indonesia" />
    <meta property="og:description" content="Samsool Admin Panel." />
    <meta property="og:image" content="/_nuxt/assets/img/farmspices.jpeg" />
        <title>Benderang Timbangan</title>
        <link rel="icon" type="image/x-icon" href="/_nuxt/assets/img/farmspices.jpeg">
        <meta content="width=device-width, initial-scale=1.0" name="viewport">
    </head>
    <header>

<nav class="navbar navbar-expand-lg navbar-light bg-light  " id="nav">
  
  
  <div class="container-fluid text-dark">
    <img src="../assets/img/farmspices.jpeg"  class="icon" alt="farmspices indonesia"/><h5></h5>
    <button   class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarTogglerDemo01" aria-controls="navbarTogglerDemo01" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    
    <div class="collapse navbar-collapse text-dark" id="navbarTogglerDemo01"  >
      <ul class="me-auto  mb-2 mb-lg-0 navbar-nav ">
          <li class="nav-item " >
            <NuxtLink :to="`/`" class="nav-link" aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'house-chimney']" class="me-3"/>Main Websites</NuxtLink>
          </li>
          <li class="nav-item " :class="[route.path.split('/')[2]=='dashboard'?'active':'']">
            <NuxtLink :to="`/admin/dashboard`" class="nav-link" aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'gauge']" class="me-3"/>Dashboard</NuxtLink>
          </li>
          <li class="nav-item " :class="[route.path.split('/')[2]=='blog'?'active':'']">
            <NuxtLink :to="`/admin/blog?page=1`" class="nav-link" aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'newspaper']" class="me-3"/>Blog</NuxtLink>
          </li>
          <li class="nav-item " :class="[route.path.split('/')[2]=='product'?'active':'']">
            <NuxtLink :to="`/admin/product?page=1`" class="nav-link" aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'mortar-pestle']" class="me-3"/>Product</NuxtLink>
          </li>
          <li class="nav-item " :class="[route.path.split('/')[2]=='users'?'active':'']">
            <NuxtLink :to="`/admin/users?page=1`" class="nav-link" aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'users']" class="me-3"/>Users</NuxtLink>
          </li>
          <li class="nav-item  "  >
            <button @click="logout" class="nav-link  " aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'right-from-bracket']" class="me-3"/>Logout</button>
          </li>

        </ul>
  </div>
  </div>
</nav>
</header>
    
        <body>
          <div v-if="this.window.loading" class="d-flex container-fluid mt-4 bd-highlight mb-3 justify-content-center">
            <div class=" justify-content-center">
              <div class="spinner-border text-secondary justify-content-center" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
            </div>
            </div>
    
                <div v-else class="d-flex row  bd-highlight mb-3">
                <slot/>
                </div>
    </body>

    </template>
    <script>
      import { userStore } from "~/stores/user";
      import { windowStore } from "~/stores/window";
      import { messageStore } from "~/stores/message";
      import Sidebar from "../components/Sidebar"
    
    export default{
      data(){
          return{
            userInstance:userStore(),
            message: messageStore(),
            route:useRoute(),
            fixed:false,
            window:windowStore()
          }
      },
        async created() {
          await this.userInstance.initToken()
          window.addEventListener("scroll", this.onScroll)
          
        },
        beforeDestroy() {
          window.removeEventListener("scroll", this.onScroll)
        },
      methods:{
          switchMinimize(){
            this.window.minimize=!this.window.minimize
            if(this.window.width=='35vh'){
              this.window.width='10vh'
              
            }
            else{
              this.window.width='35vh'
            }
          },
          async logout(){
            userStore().logout()
            await navigateTo('/admin/login')
          },
          onScroll(e) {
            let windowTop = window.top.scrollY /* or: e.target.documentElement.scrollTop */
            console.log(windowTop)
            if(windowTop > 0){
              var element = document.getElementById("nav");
              element.classList.add("fixed-top");
            }
            else{
              var element = document.getElementById("nav");
              element.classList.remove("fixed-top");
            }
          }
        },
        components:{
          Sidebar,
        },
    }
    
    </script>
    <style scoped>
    button{
  color: #1a0f0f;
}
    .footer-img{
      width: 15rem;
      height: 10rem;
    }
    body{
      min-height:1000px;
    } 
.icon{
  width: 5rem!important;
  height: 5rem!important;
}
.navbar-nav{
  display: none;
}
body{
  overflow-x: hidden;
}
    .nav-content{
      margin-left:4rem
    }
    @media (max-width: 580px) {
      .navbar-nav{
        display: block;
      }
    }
    </style>
    <style >
    a{
      color: #130e0e!important;
      list-style: none;
      border: none;
      text-decoration: none;
    }
    
    </style>
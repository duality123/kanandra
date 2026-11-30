<template>
<head>
    <meta charset="utf-8">
    <meta property="og:title" content="Farmspices Indonesia" />
    <meta property="og:description" content="Indonesian Quality Spice Supplier." />
    <meta property="og:image" content="/_nuxt/assets/img/farmspices.jpeg" />
    <title>Samsool's web</title>
    <link rel="icon" type="image/x-icon" href="/_nuxt/assets/img/farmspices.jpeg">
    <meta content="width=device-width, initial-scale=1.0" name="viewport">
</head>
<header>

  <nav class="navbar navbar-expand-lg navbar-light bg-dark " id="nav">
    
    
    <div class="container-fluid text-white">
      <img src="../assets/img/farmspices.jpeg"  class="icon" alt="farmspices indonesia"/>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarTogglerDemo01" aria-controls="navbarTogglerDemo01" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>
      
      <div class="collapse navbar-collapse text-white" id="navbarTogglerDemo01">
        <ul class="me-auto  mb-2 mb-lg-0 navbar-nav   ">
          <li class="nav-item">
            <NuxtLink to="/" class="nav-link " :class="[route.name=='index'?'active':'']" href="#">Home</NuxtLink>
          </li>
          <li class="nav-item" >
            <NuxtLink to="/projects?page=1" class="nav-link " :class="[route.path.split('/')[1]=='projects'?'active':'']"  href="#">Projects/Publications</NuxtLink>
          </li>
          <li class="nav-item">
            <a :href="`${useRuntimeConfig().public.backendURL}/media/doc/cv.pdf`" :class="[route.name=='cv'?'active':'']" class="nav-link" >CV</a>
          </li>
          <li class="nav-item">
            <NuxtLink to="/contact" :class="[route.name=='contact'?'active':'']" class="nav-link" >Contact Me</NuxtLink>
          </li>
          <li class="nav-item">
            <NuxtLink target="_blank" to="/admin/dashboard" class="nav-link">Admin</NuxtLink>
          </li>
        </ul>
        <div class="d-flex justify-content-between text-white">
          <input v-model="search" class="form-control me-2" type="search" placeholder="Search" aria-label="Search">
          <button @click="searchFunc" class="btn btn-outline-danger" >Search</button>
      </div>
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

            <div v-else class="bg-light d-flex row  bd-highlight mb-3">
              <div v-if="searchQuery " class="bg-light container-fluid mt-4 p-4">
              <div  class="d-flex p-4 bd-highlight alert alert-success">
            <div class="p-2 flex-grow-1 bd-highlight">Search result for  "{{ searchQuery }}", you might wantss to contact us if there is something you want to ask.</div>
            <div class="p-2 bd-highlight"></div>
          </div>
          </div>
          
            <slot/>
            
            </div>
            
</body>

<div class="container">
  <footer class="py-5">
    <div class="row">
      <div class="col-md-8">
        <img src="../assets/img/farmspices.jpeg" class="footer-img"/>
        <p>Samba Al Farabi (Samsool) | Software Engineer</p>
        <h3>Jakarta</h3>
        <p>Indonesia</p>
      </div>



      <div class="col-md-2">
        <h3>Section</h3>
        <ul class="nav flex-column">
          <li class="nav-item mb-2"><NuxtLink to="/" class="nav-link p-0 text-body-secondary">Home</NuxtLink></li>
          <li class="nav-item mb-2"><NuxtLink to="/projects?page=1" class="nav-link p-0 text-body-secondary">Projects</NuxtLink></li>
          <li class="nav-item mb-2"><NuxtLink :to="`${useRuntimeConfig().public.backendURL}/media/doc/cv.pdf`" class="nav-link p-0 text-body-secondary">CV</NuxtLink></li>
          <li class="nav-item mb-2"><NuxtLink to="/contact" class="nav-link p-0 text-body-secondary">Contact Me</NuxtLink></li>
        </ul>
      </div>
      <div class="col-md-2">
        <h3>Contact:</h3>
        <ul class="nav flex-column">
          <li class="nav-item mb-2"><NuxtLink to="https://wa.me/6285183564991" class="nav-link p-0 text-body-danger"><img src="../assets/img/wa.jpg" class="footer-wa"/>WhatsApp</NuxtLink></li>
          <li class="nav-item mb-2"><NuxtLink to="https://mail.google.com/mail/u/0/?to=assassinscheep@gmail.com&su=Email+Subject&body=Hello+There&tf=cm" class="nav-link p-0 text-body-danger"><img src="../assets/img/gmail.jpg" class="footer-wa"/></NuxtLink></li>
        </ul>
      </div>
      <div class="col-md-2">
        <a href="https://info.flagcounter.com/cWql"><img src="https://s11.flagcounter.com/count2/cWql/bg_FFFFFF/txt_000000/border_CCCCCC/columns_2/maxflags_10/viewers_0/labels_0/pageviews_0/flags_0/percent_0/" alt="Flag Counter" border="0"></a>
      </div>
      </div>
    <div class="d-flex flex-column flex-sm-row justify-content-between py-4 my-4 border-top">
      <p> Copyright &copy; 2025 Samsool. All rights reserved.</p>
    </div>
  </footer>
</div>
<NuxtLink to="https://wa.me/6285183564991" id="myBtn" title="Go to top"><img src="../assets/img/wa.jpg" class="wa"/>click to whatsapp me</NuxtLink>
</template>
<script>
  import { userStore } from "~/stores/user";
  import { windowStore } from "~/stores/window";
  import { messageStore } from "~/stores/message";

export default{
  data(){
      return{
        userInstance:userStore(),
        message: messageStore(),
        route:useRoute(),
        fixed:false,
        searchQuery:null,
        search:"",
        isSearch:false,
        window:windowStore()
      }
  },
    async created() {
      window.addEventListener("scroll", this.onScroll)
      let uri = window.location.search.substring(1)
      let params = new URLSearchParams(uri)
      console.log( params.get("search"))
      this.searchQuery = params.get("search")
      if(params.get("search") != null){
        this.isSearch=true
      }
    },
    async updated() {
      window.addEventListener("scroll", this.onScroll)
      this.isSearch=false
      let uri = window.location.search.substring(1)
      let params = new URLSearchParams(uri)
      
      this.searchQuery = params.get("search")
      if(params.get("search") != null){
        this.isSearch=true
      }

    },
    beforeDestroy() {
      window.removeEventListener("scroll", this.onScroll)
    },
  methods:{

      async searchFunc(){
        document.documentElement.scrollTop = 0;
        document.body.scrollTop = 0;        
        await navigateTo("/projects?page=1"+"&search="+this.search+"&limit=10")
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
      },
      async logout(){
        this.userInstance.logout()
        await navigateTo("/login")
      },
      close(){
        console.log("FCNCNCN")
        this.searchQuery=null
      }
    },
  }

</script>
<style scoped>
.footer-wa{
  width: 2rem;
  height: 2rem;
}

body{
  overflow-x: hidden;
}
.wa{
  width:4rem;
  height: 4rem;
}
#myBtn {
  border-radius: 20%;
  display: block;
  position: fixed;
  bottom: 20px;
  right: 30px;
  z-index: 99;
  font-size: 18px;
  border: none;
  outline: none;
  background-color:#bd2121!important;
  color: rgb(37, 37, 37);
  cursor: pointer;
  padding: 15px;
  border-radius: 5rem;
}



.icon{
  width: 1rem!important;
  height: 1rem!important;
}
.footer-img{
  width: 15rem;
  height: 10rem;
}
.active{

  background-color:#bd2121!important;
}
.icon{
  width:10rem;
  height: 5rem;
}
.nav-content{
  margin-left:4rem
}
body{
  min-height:1000px;
}

@media (max-width: 580px) {
  .nav-content{
  margin-left:0rem
}
    }

</style>
<style >
a{
  color: #ffffff!important;
  list-style: none;
  border: none;
  text-decoration: none;
}

</style>
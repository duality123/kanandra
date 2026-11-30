<template>
  <NuxtLayout name="base">
    <div class="bg-light rounded-3">
      <div class="container-fluid text-center">
        <h1 class="display-5 fw-bold mb-4">Projects</h1>
        <h4> My other projects/source codes can be found on my Github or Gitlab</h4>
        <div class="d-flex row ">
         <div class="col-sm-4 mb-4" v-for="(product) in products" >
        <div class="card bg-light" style="width:350px;">
          <div v-if="product.documentations.length!=0">
          <video v-if="product.documentations[0].split('.')[1]=='mp4'" class="img-product" controls >
                <source :src="`${product.documentations[0]}`" type="video/mp4">
                Your browser does not support the video tag.
              </video>
          <img v-else class="card-img-top img-product" :src="`${product.documentations[0]}`" alt="Card image">
          </div>
          <div class="card-body">
            <p class="card-text">
            <small class="text-muted me-3"><font-awesome-icon :icon="['far', 'calendar']" class="me-2"/>{{ product.createdAt.split("T")[0] }}</small>
        <small class="text-muted"><font-awesome-icon :icon="['fas', 'code']" class="me-2"/>{{ product.specifications }}</small></p>
            <h4 class="card-title">{{product.title}}</h4>
            <p class="card-text">{{product.body.substring(0,100)}}</p>
            <NuxtLink :to="`/projects/${product.id}`" href="#" class="btn btn-primary text-white"><font-awesome-icon :icon="['fas', 'circle-info']" class="me-2"/>Read More</NuxtLink>
          </div>
        </div>
        </div>
        </div>
        
      </div>
      <div class="mb-2">
        <nav aria-label="...">
        <ul class="pagination" v-if="pagination">
          <li class="page-item" v-if="pagination.prev">
            <span class="page-link" @click="nextPage(pagination.prev)">Previous</span>
          </li>
          <li class="page-item" :class="[route.query['page'] == index ? 'active' : '']" v-for="index in pagination.nums" aria-current="page">
            <span class="page-link" @click="nextPage(index)">{{ index }}</span>
          </li>
          <li class="page-item" v-if="pagination.next">
            <span class="page-link" @click="nextPage(pagination.next)">Next</span>
          </li>
        </ul>
      </nav>
      </div>
    </div>
  </NuxtLayout>
</template>

    <script >
    import { windowStore } from "~/stores/window";
  export default{
    data(){
      return{
        route:useRoute(),
        products:[],
        search:"",
        pagination:{},
        window:windowStore()
      }
    },
    async mounted(){
        
        await this.getData()
        this.window.loading=false
    },
    async updated(){
        
        await this.getData()
        this.window.loading=false
    },
    methods:{
      async getData(){
        this.window.loading=true
        let uri = window.location.search.substring(1)
        let params = new URLSearchParams(uri)
        let page =1
        if(params.get('page')){
          page=params.get('page')
        }
        if(params.get('search')){
          this.search=params.get('search')
        }
        await $fetch(`${useRuntimeConfig().public.backendURL}/api/project/?page=${page}&search=${this.search}&limit=9`, {
                method: 'GET'
              })
                .then(response => {
                  console.log(response.data)
                  this.products = response.data
                  this.pagination=response.pagination
                })

                .catch(error => {
                })
          },
      async nextPage(num){
        document.documentElement.scrollTop = 0;
        document.body.scrollTop = 0;  
        await navigateTo("/project/?page="+num+"&search="+this.search) 
      },
    }
  }

    </script>
    <style scoped>
    .pagination{
      margin-left:35rem;
    }
    .carousel-control-next-icon{
      background-image:url("../assets/img/next.png") 
    }
    .carousel-control-prev-icon{
      background-image:url("../assets/img/prev.png") 
    }
    .hideButton{
      cursor:pointer;
    }
    .card{
      box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19)!important;
      text-align: center!important;
    }
    </style>
        <style scoped>
          .img-product{
      width:21.8rem;
      height:15rem;
          }
        .bgwelcome{
          background-image:url("../assets/img/spices.jpg")  ;
        }
        /* Modal Content */
        .modal-content {
          background-color: #fefefe;
          margin-top: 3rem;
          margin-left: 25rem;
          padding: 20px;
          border-radius: 25px;
          width: 1000px;
          height:250px;
          text-align: center;
        }
        .modal-content-col {
          background-color: #fefefe;
          margin-top: 3rem;
          margin-left: 25rem;
          padding: 20px;
          border-radius: 25px;
          width: 800px;
          height:550px;
          text-align: start;
        }
        .hide{
          display: none;
        }
        .show{
          display: block;
        }
        .container-fluid{
          margin-top: 8vh!important;
        }
        .modal-close{
          background-color: transparent;
          border:none;
        }
        @media (max-width: 580px) {
    .pagination{
       margin-left:3rem;
    }      
      }   
        </style>
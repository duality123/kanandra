<template>
    <NuxtLayout name="base">
        <div class="bg-light rounded-3">
        <div class="container-fluid p-4  bg-light" >
  <div class="row">
    <div class="col-md-4">
      <div id="carouselExample" class="carousel slide">
            <div class="carousel-inner">
  <div class="carousel-item" v-for="(doc, index) in product.documentations" :class="{ 'active': index === 0 }" >
    <div class="video-container" v-if="doc.split('.')[1] === 'mp4'" >
      <video controls class="d-block w-100">
        <source :src="`${doc}`" type="video/mp4">
        Your browser does not support the video tag.
      </video>
      <button class="play-button" @click="playPause()">Click here to Play the Video</button>
    </div>
    <div v-else>
      <img :src="`${doc}`" class="d-block w-100" alt="...">
    </div>
  </div>
</div>
<button class="carousel-control-prev" type="button" data-bs-target="#carouselExample" data-bs-slide="prev">
    <span class="carousel-control-prev-icon" aria-hidden="true"></span>
    <span class="visually-hidden">Previous</span>
  </button>
  <button class="carousel-control-next" type="button" data-bs-target="#carouselExample" data-bs-slide="next">
    <span class="carousel-control-next-icon" aria-hidden="true"></span>
    <span class="visually-hidden">Next</span>
  </button>
          </div>
        </div>
    <div class="col-md-8">
      <div class="card-body">
        <h2 class="card-title mt-2 mb-2 ">{{ product.title }}</h2>
        <p class="card-text">
            <small class="text-muted me-3"><font-awesome-icon :icon="['far', 'calendar']" class="me-2"/>{{ product.updatedAt.split("T")[0] }}</small>
        <small class="text-muted"><font-awesome-icon :icon="['fas', 'code']" class="me-2"/>{{ product.specifications }}</small></p>
        <p class="card-text">{{ product.body }}</p>
      </div>
    </div>
  </div>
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
                    product:{},
                    window:windowStore()
                }
            },
            async created(){
                await this.getProduct()

            },
            methods:{

            playPause(){
              var video = document.querySelector('video');
              var button = document.querySelector('.play-button');
              if (video.paused) {
                video.play();
                button.style.display = 'none';
              } else {
                video.pause();
                button.style.display = 'block';
              }
            },
                async getProduct(){
                  this.window.loading=true
                    await $fetch(`${useRuntimeConfig().public.backendURL}/api/project/${this.route.path.split("/")[2]}`, {
                method: 'GET'
              })
                .then(response => {
                  this.product = response
                  this.window.loading=false
                })

                .catch(error => {
                })
                }
            }
        }  
  
      </script>
      <style scoped>
  .video-container {
    position: relative;
    width: 100%;
  }
  video {
    width: 100%;
  }
  .play-button {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    background-color: #bd2121;
    color: rgb(17, 17, 17);
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
  }

      .carousel-control-next-icon{
        background-image:url("../../assets/img/next.png");
        width:4rem;
        height:3rem;
      }
      .carousel-control-prev-icon{
        background-image:url("../../assets/img/prev.png");
        width:4rem;
        height:3rem; 
      }
      .hideButton{
        cursor:pointer;
      }
      </style>
          <style scoped>
            .img-product{
        width:25rem;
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
          
          </style>
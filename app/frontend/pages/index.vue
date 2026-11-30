<template>
  <NuxtLayout name="base">
    <div class="notmobile product mt-4 mb-4 bg-light rounded-3">
      <div class="container-fluid text-center ">
        <h1 class="display-5 fw-bold mt-4">Samba Al Faraby (Samsool)<a target="_blank" href="https://github.com/duality123"><img src="../assets/img/github.jpg" class="social"></a></h1>
        <h5 class="display-6 fw-bold ">About Me :</h5>
        <div class="py-2 d-flex justify-content-center align-items-center text-center ">
        <h3>I'm a software engineer from Jakarta, Indonesia with experience in Fullstack web development, GIS, data science, Internet of Things, robotics, clouds, mobile app development, linux, computer network, and system administration. I graduated from the Indonesia University of Education with a bachelor's degree in Maritime Information System, I enjoy learning new things, enjoy doing exciting projects, enjoy doing challenges, i like complexity but also with efficiency, and enjoy developing myself to be better.</h3>
        </div>
        <div class="text-center mt-2"><NuxtLink to="/projects?page=1" class="btn btn-danger text-white">Checkout My Personal Projects</NuxtLink></div>
      </div>
      </div>
    <div class="mb-4 bg-light rounded-3 notmobile mt-4 ">
      <div class="py-2 d-flex justify-content-center align-items-center text-center ">
        <h1 class="display-5 fw-bold">Education :</h1>
      </div>
      <div class="row p-5">
        <div class="col-md-5">
          <img src="../assets/img/sik.png" class="img-work" alt="farmspices indonesia"/>
        </div>
        <div class="col-md-6">
      <div class="py-2">
        <h1 class="display-5 fw-bold">Indonesia University of Education</h1>
        <h5 class="fw-bold">B.Sc Maritime Information System (GPA: 3.56/4.00)</h5>
        <h5 class="fw-bold">2020 - 2025</h5>
      </div>
      <ol>
        <li>Awards: Won the ASIK 2023 hackathon, category: IoT, Machine Learning, Web Development.</li>
        <li>Bachelor Thesis: DESIGN OF AN WATER QUALITY MONITORING SYSTEM AND AUTOMATIC FISH FEEDER  USING COMPUTER VISION-BASED CONTROL. <NuxtLink to="https://repository.upi.edu/142346/" class="btn btn-danger text-white">Abstract</NuxtLink></li>
      </ol>
    </div>
   </div>
    </div>
    <div class="mb-4 bg-light rounded-3 notmobile mt-4 ">
      <div class="py-2 d-flex justify-content-center align-items-center text-center ">
        <h1 class="display-5 fw-bold">Work Experience :</h1>
      </div>
      <div class="row p-5">
        <div class="col-md-5">
          <img src="../assets/img/Logo_Len_Industri_Baru.png" class="img-work" alt="farmspices indonesia"/>
        </div>
        <div class="col-md-6">
      <div class="py-2">
        <h1 class="display-5 fw-bold">PT LEN INDUSTRI</h1>
        <h5 class="fw-bold">Backend Developer Intern</h5>
        <h5 class="fw-bold">February 2023 - July 2023</h5>
      </div>
      <ol>
        <li>Created user management and real-time geospatial two-dimentional figure communications backend services.</li>
        <li>Done API integration with frontend developers.</li>
        <li>Performed unit testing on various backend microservices.</li>
        <li>Created prototypes on sensor handler backend services.</li>
      </ol>
      <div class="py-2">
        <p>Tech Stacks: FastAPI, PostgreSQL,PostGIS, Python Unit Test, Kafka, RabbitMQ, Websocket, Quarkus, Oat++ </p>
      </div> 
    </div>
        <div class="col-md-5">
          <img src="../assets/img/citiasia.png" class="img-work" alt="farmspices indonesia"/>
        </div>
        <div class="col-md-6">
      <div class="py-2">
        <h1 class="display-5 fw-bold">PT Citiasia Internasional</h1>
        <h5 class="fw-bold">Fullstack Developer Intern</h5>
        <h5 class="fw-bold">August 2022 - January 2023</h5>
      </div>
      <ol>
        <li>Developed Fullstack web application called Blanjaloka. This is a web application for investors and small-to-medium sized traders. In this application, investors can create small-to-medium sized business plans and courses,then find and invest in small-to-medium sized traders whose enrolled the investor's courses after the traders have successfully complete the course.</li>
      </ol>
      <div class="py-2">
        <p>Tech Stacks: Laravel, MySQL, Bootstrap, Intertia.js, Vue.js </p>
      </div> 
    </div>
        <div class="col-md-5 mt-4">
          <img src="../assets/img/dkp.png" class="img-work" alt="farmspices indonesia"/>
        </div>
        <div class="col-md-6 mt-4">
      <div class="py-2">
        <h1 class="display-5 fw-bold">DKP Pati</h1>
        <h5 class="fw-bold">Fullstack Developer Intern</h5>
        <h5 class="fw-bold">February 2022 - July 2022</h5>
      </div>
      <ol>
        <li>Developed web news and webgis application called Sisirpati. </li>
      </ol>
      <div class="py-2">
        <p>Tech Stacks: Django, Leaflet.js, MySQL </p>
      </div> 
    </div>
   </div>
    </div>
    <div class="notmobile product mt-4 mb-4 bg-light rounded-3">
      <div class="container-fluid text-center ">
        <h1 class="display-5 fw-bold mt-4">Skills :</h1>
        <div class="py-2 d-flex justify-content-center align-items-center text-center ">
        <h3>Python, Java, C++, Go, JavaScript, TypeScript, PHP, Rust, HTML, CSS, WebRTC, Canvas2D, Websocket, Leaflet.js, Web technologies, MongoDB, PostgreSQL, MySQL , SQLite, Docker, Memcached, AWS, GCP, Oracle Cloud, Kafka, RabbitMQ, MQTT, Robot Operating System (ROS), Microcontrollers, Microchip, Linux server, Control System, Electronics, Sensors, Data science python tools, GIS Tools, monolith arch, microservice arch</h3>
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
    products:[],
    blogs:[],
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
},

}
}

</script>
    <style scoped>
      .card{
      box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19)!important;
      text-align: center!important;
    }
.icon{
  width: 2rem;
  height: 30rem;
}
.social{
  margin-right:2rem;
  margin-left:2rem;
  cursor:pointer;
  width:3rem;
  height:3rem;
}
.img-work{
  width:30rem;
  height:20rem;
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
    </style>
        <style scoped>
          .img-contact{
      width:10rem;
      height:10rem;
          }
          .img-car{
      width:15rem;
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
        .notmobile{
          padding-left: 2rem;
          padding-right: 2rem;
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
            iframe{
              width: 300px;
              height:250px;
            }
.img-work{
  width:15rem;
  height:10rem;
}
            .product{
              padding-left: 1rem;
              padding-right: 1rem;
            }
    }    
        </style>
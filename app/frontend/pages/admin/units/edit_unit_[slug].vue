<template>
    <NuxtLayout name="sideadmin">
      <div class="container-fluid text-dark mb-3">
        <ul class="d-flex justify-content-start bd-highlight mb-3">
                    <li class="p-2" ><NuxtLink :to="`/admin/projects?page=1`" class="nav-link "  aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'mortar-pestle']" class="me-3"/>Product</NuxtLink></li>
                    <li class="p-2">/</li>
                    <li class="p-2"><NuxtLink :to="`/admin/project/edit_product_${route.params.slug}`" class="nav-link "  aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'file']" class="me-3"/>Edit blog</NuxtLink></li>                
                  </ul>
      <h3>Edit Product</h3>
        <form @submit.prevent="submit">
        <div class="mb-3 text-dark">
          <label for="titleInput" class="form-label">Token</label>
          <input v-model="form.token" type="text" class="form-control" id="titleInput" aria-describedby="titleHelp">
          <small v-if="form.errors['token']" class="text-danger text-small">{{ form.errors['title']}}</small>
          <div id="titleHelp" class="form-text">Token dropbox.</div>
        </div>
          <div class="mb-3 text-dark">
            <label for="titleInput" class="form-label">Title</label>
            <input v-model="form.title" type="text" class="form-control" id="titleInput" aria-describedby="titleHelp">
            <small v-if="form.errors['title']" class="text-danger text-small">{{ form.errors['title']}}</small>
            <div id="titleHelp" class="form-text">Judul produk.</div>
        
          </div>
          <div class="mb-3 text-dark">
            <label for="cert" class="form-label">Certificate:</label>
            <p id="ssl">{{ certName }}</p>
            <input type="file" @change="changeTLS($event)" class="mt-2" id="certificateInput">
            <small v-if="form['errors']['certificate']" class="text-danger text-small">{{ form['errors']['certificate']}}</small>
          </div>
          <div class="mb-3 text-dark">
            <label for="mediaInput" class="form-label mb-2">Media (Gambar/Video)</label>
            <div class="bd-highlight mb-3">
              <div class="d-flex p-2 bd-highlight alert alert-success" v-for="(item, index) in form.old_documents" :key="index">
            <div class="p-2 flex-grow-1 bd-highlight">{{item}}</div>
            <div class="p-2 bd-highlight"><span @click="removeOldImage(index)" aria-hidden="true">&times;</span></div>
          </div>
          <div class="d-flex p-2 bd-highlight alert alert-success" v-for="(item, index) in prevImage" :key="index">
            <div class="p-2 flex-grow-1 bd-highlight">{{item}}</div>
            <div class="p-2 bd-highlight"><span @click="removeImage(index)" aria-hidden="true">&times;</span></div>
          </div>
            </div>
            <input @change="addGambar($event)" type="file" class="mt-2" id="mediaInput">
            <small v-if="form['errors']['documents']" class="text-danger text-small">{{ form['errors']['documents']}}</small>
          </div>
                  <div class="mb-3 text-dark">
                    <label for="content" class="form-label">Content</label>
                    <textarea class="form-control" v-model="form.body" id="content" rows="3"></textarea>
                    <small v-if="form['errors']['body']" class="text-danger text-small">{{ form['errors']['body']}}</small>
                    <div id="emailHelp" class="form-text">Deskripsi produk.</div>
                  </div>
                  <div class="mb-3 text-dark">
                    <label for="spec" class="form-label">Specifications</label>
                    <textarea class="form-control" v-model="form.specifications" id="spec" rows="3"></textarea>
                    <small v-if="form['errors']['specifications']" class="text-danger text-small">{{ form['errors']['specifications']}}</small>
                    <div id="emailHelp" class="form-text">Spesifikasi poduk.</div>
                  </div>
                  <button type="submit" class="btn btn-primary">Submit</button>
                </form>
              </div>
          </NuxtLayout>
      </template>
      <script setup>
     import { ref, onMounted } from 'vue'
      import { messageStore }  from "~/stores/message";
      import { userStore } from "~/stores/user";
      import { windowStore } from "~/stores/window";
      const window =windowStore()
      const userGet = userStore().getUserData()
      const userInstance  = userStore()
      onMounted(async() => {
        definePageMeta({
          middleware: ['auth']
        })
        console.log(route.path.split("/")[3].split("_")[2])
        await $fetch(`${useRuntimeConfig().public.backendURL}/api/project/${route.path.split("/")[3].split("_")[2]}`, {
                method: 'GET'
              })
                .then(response => {
                  form.value.title = response.title
                  form.value.body = response.body
                  form.value.old_documents = response.documentations
                  form.value.specifications =response.specifications
                  certName.value=response.certificate

                })

                .catch(async(error) => {
                  if(error.status==403){
                    await navigateTo("/admin/login")
                  }
                })
        window.loading=false
      })
      const route = useRoute()
      const isDisabled = ref(false)
      const form = ref({  title:"",
                          body:'',
                          certificate:"", 
                          old_documents:[],
                          documents:[],
                          specifications:"",
                          token:"",
                          errors:{
                            title:"",
                            body:'',
                            certificate:"", 
                            documents:"",
                            specifications:"",
                            token:""
                          }
                      })
  const prevImage = ref([]);
  const certName = ref("");
  const changeTLS =(event)=>{
      certName.value= event.target.files[0].name
      form.value.certificate = event.target.files[0];
      event.target.value="";
  }
  
  
  const addGambar = (event) => {
    form.value.documents.push(event.target.files[0])
    console.log(event.target.files)
    prevImage.value.push(event.target.files[0].name);
    }
  
  const removeImage = (index) => {
    prevImage.value.splice(index, 1)
    form.value.documents.splice(index, 1)
  }   
  
  
  const removeOldImage = (index) => {
    form.value.old_documents.splice(index, 1)
  }   
  
  const submit =async()=>{
            let data = new FormData() 
            data.append('id',route.path.split("/")[3].split("_")[2])
            data.append('title',form.value.title)
            data.append('body',form.value.body)
            data.append('token',form.value.token)
            for(let doc of form.value.old_documents){
              data.append('old_documents',doc)
            }
            for(let doc of form.value.documents){
              data.append('documents',doc)
            }
            data.append('certificate',form.value.certificate)
            data.append('specifications',form.value.specifications)
            await $fetch(`${useRuntimeConfig().public.backendURL}/api/project/`, {
             headers: {
                  "Authorization":`Bearer ${userInstance.token}`,
                },
              method: 'PUT',
              body: data
            })
            .then(response=>{
              console.log(response)
              form.value['errors']= {token:"",title:"",body:'',certificate:"", documents:"",category:"",specifications:"",shipping:""}
              document.documentElement.scrollTop = 0;
              document.body.scrollTop = 0;
              messageStore().status.success = "Data berhasil dieditt !"
              
            }).
            catch(error=>{
              console.log("test")
                console.log(error.data)
                form.value['errors']= error.data
             })    
             
            }
      </script>
      <style scoped>
      .custom-file-input::-webkit-file-upload-button {
        visibility: hidden;
      }
      .card-img{
        width: 30%!important;
      }
      .item {
      position:relative;
      padding-top:20px;
      display:inline-block;
      margin-right: 1rem;
  }
  ul {
      list-style-type: none;
      margin: 0;
      padding: 0;
    }
    li{
      cursor:pointer;
    }
  .notify-badge{
      cursor:pointer;
      position: absolute;
      left:7rem;
      top:1rem;
      background:rgb(238, 224, 224);
      text-align: center;
      color:rgb(8, 0, 0);
      padding:15px 15px;
      font-size:20px;
  }
      .d-flex{
        padding: 2px;
      }
      .custom-file-input::before {
        content: 'Upload media';
        display: inline-block;
        background: linear-gradient(top, #f9f9f9, #e3e3e3);
        border: 1px solid #999;
        border-radius: 3px;
        padding: 5px 8px;
        outline: none;
        white-space: nowrap;
        -webkit-user-select: none;
        cursor: pointer;
        text-shadow: 1px 1px #fff;
        font-weight: 700;
        font-size: 10pt;
      }
      .custom-file-input:hover::before {
        border-color: black;
      }
      .custom-file-input:active::before {
        background: -webkit-linear-gradient(top, #e3e3e3, #f9f9f9);
      }
      .custom-file-input{
        margin-left: 2px;
        width:30%;
      }
        h2{
        text-decoration:underline;
      }
      .preview{
        padding-top:2rem;
        width:13rem;
        height:13rem;
      }
      .profile{
          margin-left: 150px;
      }
      
      @media (max-width: 580px) {
       .responsive-item{
            display: block;
          }
       .profile{
           margin-left: 100px;
       }
       .custom-file-input{
           margin-left: 110px;
           width:60%;
       }
      }
      </style>
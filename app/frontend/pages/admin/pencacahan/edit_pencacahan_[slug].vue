<template>
    <NuxtLayout name="sideadmin">
      <div class="container-fluid text-dark mb-3">
        <ul class="d-flex justify-content-start bd-highlight mb-3">
                    <li class="p-2" ><NuxtLink :to="`/admin/users?page=1`" class="nav-link "  aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'users']" class="me-3"/>Product</NuxtLink></li>
                    <li class="p-2">/</li>
                    <li class="p-2"><NuxtLink :to="`/admin/users/edit_user_${route.params.slug}`" class="nav-link "  aria-current="page" href="#"><font-awesome-icon :icon="['fas', 'file']" class="me-3"/>Edit Users</NuxtLink></li>                
                  </ul>
      <h3>Edit Users</h3>
        <form @submit.prevent="submit">
          <div class="mb-3 text-dark">
            <label for="titleInput" class="form-label">Username</label>
            <input v-model="form.username" type="text" class="form-control" id="titleInput" aria-describedby="titleHelp">
            <small v-if="form.errors['username']" class="text-danger text-small">{{ form.errors['username']}}</small>
            <div id="titleHelp" class="form-text">Judul produk.</div>
        
          </div>
          <div class="mb-3 text-dark">
            <label for="categoryInput" class="form-label">Ubah Password</label>
            <input type="password" v-model="form.password" class="form-control" id="categoryInput" aria-describedby="categoryHelp">
            <small v-if="form['errors']['password']" class="text-danger text-small">{{ form['errors']['password']}}</small>
            <div id="categoryHelp" class="form-text">Ubah Password</div>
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
        await $fetch(`${useRuntimeConfig().public.backendURL}/api/users/${route.path.split("/")[3].split("_")[2]}`, {
                headers: {
                  "Authorization":`Bearer ${userInstance.token}`,
                },
                method: 'GET'
              })
                .then(response => {
                    console.log(response)
                  form.value.id = response.id
                  form.value.username = response.username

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

      const form = ref({  id:"",
                          username:"",
                          password:"",
                          errors:{
                          }
                      })

  const submit =async()=>{
            let payload = {"id":form.value.id,"username":form.value.username,"password":form.value.password}
            await $fetch(`${useRuntimeConfig().public.backendURL}/api/users/`, {
             headers: {
                  "Authorization":`Bearer ${userInstance.token}`,
                },
              method: 'PUT',
              body: JSON.stringify(payload)
            })
            .then(response=>{
              console.log(response)
              form.value['errors']= {}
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
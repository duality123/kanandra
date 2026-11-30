<template>
    <NuxtLayout name="admin">
		<div class="container-fluid mt-4 p-4">
		<div class="row justify-content-center">
			
<div class="col-md-6   mb-5">
<div class="card bg-light" >
  <div class="card-body">
  	<h2 class="text-center ">Login</h2>
  	 <form @submit.prevent="submit">
<div class="mb-3">
  <label for="exampleFormControlInput1" class="form-label ">Username </label>
  <input v-model="form.username" type="text" class="form-control" id="exampleFormControlInput1" placeholder="Isikan username anda">
    <small v-if="form.errors.username" class="text-danger text-small">{{ form.errors.username }}</small>
</div>
<div class="mb-3">
  <label for="exampleFormControlTextarea1" class="form-label ">Password</label>
  <input v-model="form.password" type="password" class="form-control" id="exampleFormControlInput1" placeholder="Masukkan Password anda">
  <small v-if="form.errors.password" class="text-danger text-small">{{ form.errors.password }}</small>
</div>
<div class="mb-3">
<button type="submit" class="w-100 btn btn-lg btn btn-primary">
   Login
</button>
</div>
</form>
  </div>
</div>
</div>
</div>
	</div>
    </NuxtLayout>
</template>
<script setup>
import { messageStore }  from "~/stores/message";
import { userStore }  from "~/stores/user";
import jwt_decode from "jwt-decode";
import { windowStore }  from "~/stores/window";
import { ref,onMounted } from 'vue';

const  message = messageStore()  
const route = useRoute()
const auth = userStore()
const userInit = userStore()
onMounted(async()=>{
  windowStore().loading=false
  if(await auth.initToken()){
    await navigateTo("/admin/dashboard")
  }
})
const form = ref({ password:"",
                   username:"",
                   errors:{}})
const submit = async()=>{
      const data = {
          username:form.value.username,
          password:form.value.password,
        }
      await $fetch(`${useRuntimeConfig().public.backendURL}/api/login/`, {
        method: 'POST',
        body: JSON.stringify(data)
      })
        .then(async(response) => {
          console.log(response)
          userInit.token=response.token;
          let decodedHeader = jwt_decode(userInit.token);
          localStorage.setItem('token', JSON.stringify( userInit.token))

          ///decodedHeader = JSON.parse(decodedHeader);
          console.log(decodedHeader)
          let user =JSON.stringify(decodedHeader.upn)
          
          localStorage.setItem('user', user)
          userInit.userData = JSON.parse(user)
          console.log( userInit.userData)
          await navigateTo("/admin/dashboard")

          })
      .catch(error=>{
        console.log("test")
        console.log(error)
        form.value.errors.username= error.data['username']
        form.value.errors.password= error.data['password']
       })    
       
}
</script>
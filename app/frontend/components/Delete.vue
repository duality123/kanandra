<template>
  <div class="col-lg-8">

<div id="myModal" class="modal" v-if="popup">
<div class="modal-content">
<div class=" d-flex justify-content-end">
<button @click="$emit('toggleClose')" type="button" class="close" data-dismiss="modal" aria-label="Close" style="max-width: 20px;">
<span aria-hidden="true">&times;</span>
</button>
</div>
<div class=" d-flex justify-content-between">
<img src="../assets/img/alert.png" class="alert-img">
</div>
<div class="d-flex justify-content-center text-center mt-4" style="margin-left: 1rem;">
 <h6 class="text-danger">{{pesan}}</h6>
</div>
<div class="d-flex flex-column flex-lg-row justify-content-center gap-3 gap-lg-4 mt-1">
   <button @click="$emit('toggleClose')" class="btn btn-primary text-primary-blue-6 text-white py-2 border-5">Batal</button>
   <button @click="hapusAction()" class="btn btn-outline-primary py-2 btn_custom_outline">
       Ya</button>
</div>
</div>
</div>
</div>
</template>
<script>
import { userStore } from "~/stores/user";
import { messageStore }  from "~/stores/message";
export default{
data(){
  return{
    token:null
  }
},
props:{
 pesan:String,
 url:String,
 id:String,
 popup:Boolean,
},
methods:{
 async hapusAction(){
     await $fetch(`${useRuntimeConfig().public.backendURL}/api/${this.url}/${this.id}`, {
               method: 'delete',
             })
               .then(response => {
                  messageStore().flash("success","Item berhasil dihapus")
                  this.$emit('deleteInEmitter')   
               })
               .catch(error => {
                 console.log(error)
               }) 
 }
}
}
</script>
<style scoped>
.alert-img{
  width: 50%; 
  margin-left: 8rem;
}
.btn_custom_outline:hover {
 color: #FFFFFF !important;
}
.close{
border-width: 0px;
background-color: white;
}

.modal-content{
height: 500px;
overflow-y: auto;
}

.modal {
position: fixed; /* Stay in place */
padding-top: 40px; /* Location of the box */
left: 0;
display: block;
top: 0;
width: 100%; /* Full width */
height: 100%; /* Full height */
overflow: auto; /* Enable scroll if needed */
background-color: rgb(0,0,0); /* Fallback color */
background-color: rgba(0,0,0,0.1); /* Black w/ opacity */
}

/* Modal Content */
.modal-content {
background-color: #fefefe;
margin-top: 3rem;
margin-left: 25rem;
padding: 20px;
border-radius: 25px;
width: 40%;
height:450px;
text-align: center;
}
.hide{
display: none;
}
.show{
display: block;
}
@media (max-width: 580px) {
  .alert-img{
  width: 50%; 
  margin-left: 4rem;
}
  .modal {
position: fixed; /* Stay in place */
padding-top: 40px; /* Location of the box */
left: 0;
display: block;
top: 0;
width: 100%; /* Full width */
height: 100%; /* Full height */
overflow: auto; /* Enable scroll if needed */
background-color: rgb(0,0,0); /* Fallback color */
background-color: rgba(0,0,0,0.1); /* Black w/ opacity */
}

/* Modal Content */
.modal-content {
background-color: #fefefe;
margin-top: 3rem;
margin-left: 2rem;
padding: 20px;
border-radius: 25px;
width: 80%;
height:450px;
text-align: center;
}
}

.close{
background-color: transparent;
border:none;
}

</style>

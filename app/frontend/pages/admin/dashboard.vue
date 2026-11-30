<template>
    <NuxtLayout name="sideadmin">
          <div class="row g-4 justify-content-center text-dark">
                    <div class="col-sm-9 col-md-4">
                        <div class="bg-light rounded d-flex align-items-center p-4">
                            <div class="ms-3">
                                <p class="mb-2">Units</p>
                                <h4 class="mb-0" id="suhuNum" v-if="this.units">{{ units }}</h4>
                                <h4 class="mb-0" id="suhuNum" v-else>-</h4>
                            </div>
                        </div>
                    </div>
                    <div class="col-sm-9 col-xl-4">
                        <div class="bg-light rounded d-flex align-items-center p-4">
                            <div class="ms-3">
                                <p class="mb-2">Pencacahan</p>
                                <h4 class="mb-0" id="suhuNum" v-if="this.pencacahan">{{ pencacahan }}</h4>
                                <h4 class="mb-0" id="suhuNum" v-else>-</h4>
                            </div>
                        </div>
                    </div>
                    <div class="col-sm-9 col-xl-4">
                        <div class="bg-light rounded d-flex align-items-center p-4">
                            <div class="ms-3">
                                <p class="mb-2">Pencacahan Berat Cocok</p>
                                <h4 class="mb-0" id="suhuNum" v-if="this.pencacahan_cocok">{{ pencacahan_cocok }}</h4>
                                <h4 class="mb-0" id="suhuNum" v-else>-</h4>
                            </div>
                        </div>
                    </div>
                    <div class="col-sm-9 col-xl-4">
                        <div class="bg-light rounded d-flex align-items-center p-4">
                            <div class="ms-3">
                                <p class="mb-2">Pencacahan Berat Tidak Cocok</p>
                                <h4 class="mb-0" id="suhuNum" v-if="this.pencacahan_tidak_cocok">{{ pencacahan_tidak_cocok }}</h4>
                                <h4 class="mb-0" id="suhuNum" v-else>-</h4>
                            </div>
                        </div>
                    </div>
                </div>
              </NuxtLayout>
</template>
<script>
import { windowStore } from "~/stores/window";
export default{
  data(){
    return{
      units:null,
      pencacahan:null,
      pencacahan_cocok:null,
      pencacahan_tidak_cocok:null,
      window:windowStore()
    }
  },
  async mounted() 
  {

    await $fetch(`${useRuntimeConfig().public.backendURL}/api/dashboard`, {
                method: 'GET'
              })
                .then(response => {
                  this.units= response.unit
                  this.pencacahan=response.pencacahan
                  this.pencacahan_cocok=response.pencacahan_cocok,
                  this.pencacahan_tidak_cocok=response.pencacahan_tidak_cocok
                  console.log(response.units)
                })

                .catch(async(error) => {
                  if (error.status==403){
                    userStore().logout()
                    await navigateTo("/admin/login")
                  }
                })
      
    this.window.loading=false
          },
      
}
</script>
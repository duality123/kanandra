<template>
  <NuxtLayout name="sideadmin">

    <div class="container-fluid text-dark mb-3">

      <!-- ============================= -->
      <!-- BREADCRUMB -->
      <!-- ============================= -->

      <ul
        class="d-flex justify-content-start bd-highlight mb-3 breadcrumb-custom"
      >

        <li class="p-2">

          <NuxtLink
            to="/admin/projects?page=1"
            class="nav-link"
            aria-current="page"
          >

            <font-awesome-icon
              :icon="['fas', 'mortar-pestle']"
              class="me-3"
            />

            Product

          </NuxtLink>

        </li>

        <li class="p-2">
          /
        </li>

        <li class="p-2">

          <span class="nav-link">

            <font-awesome-icon
              :icon="['fas', 'file']"
              class="me-3"
            />

            New Unit

          </span>

        </li>

      </ul>


      <!-- ============================= -->
      <!-- TITLE -->
      <!-- ============================= -->

      <h3 class="mb-4">
        New Unit
      </h3>


      <!-- ====================================================== -->
      <!-- STEP 1 : CREATE UNIT -->
      <!-- ====================================================== -->

      <div v-if="!unitCreated">

        <div class="card">

          <div class="card-body">

            <h5 class="card-title mb-4">
              Create Unit
            </h5>


            <form @submit.prevent="submit">

              <!-- BERAT -->

              <div class="mb-3">

                <label
                  for="beratInput"
                  class="form-label"
                >
                  Berat
                </label>


                <input
                  id="beratInput"
                  v-model="form.berat"
                  type="number"
                  step="any"
                  class="form-control"
                  placeholder="Masukkan berat unit"
                  required
                />


                <small
                  v-if="form.errors.berat"
                  class="text-danger"
                >
                  {{ form.errors.berat }}
                </small>


                <div class="form-text">
                  Berat unit.
                </div>

              </div>


              <!-- SUBMIT -->

              <button
                type="submit"
                class="btn btn-primary"
                :disabled="loading"
              >

                <span
                  v-if="loading"
                  class="spinner-border spinner-border-sm me-2"
                ></span>


                <font-awesome-icon
                  v-else
                  :icon="['fas', 'plus']"
                  class="me-2"
                />


                {{ loading ? 'Menyimpan...' : 'Create Unit' }}

              </button>

            </form>

          </div>

        </div>

      </div>


      <!-- ====================================================== -->
      <!-- STEP 2 : QR CODE + FOTO -->
      <!-- ====================================================== -->

      <div v-else>

        <!-- ================================================== -->
        <!-- INFORMASI UNIT -->
        <!-- ================================================== -->

        <div class="card mb-4">

          <div class="card-body">

            <h5 class="card-title mb-3">
              Informasi Unit
            </h5>


            <div class="row">

              <div class="col-md-6 mb-2">

                <strong>
                  Unit ID
                </strong>

                <div>
                  {{ createdUnit.id }}
                </div>

              </div>


              <div class="col-md-6 mb-2">

                <strong>
                  Berat
                </strong>

                <div>
                  {{ createdUnit.berat }}
                </div>

              </div>


              <div class="col-md-6 mb-2">

                <strong>
                  Nomor Unit
                </strong>

                <div>
                  {{ createdUnit.barcode }}
                </div>

              </div>

            </div>

          </div>

        </div>


        <!-- ================================================== -->
        <!-- QR CODE 2D -->
        <!-- ================================================== -->

        <div class="card mb-4">

          <div class="card-body">

            <h5 class="card-title mb-4">
              QR Code Unit
            </h5>


            <div class="text-center">

              <!-- ============================================ -->
              <!-- QR IMAGE -->
              <!-- ============================================ -->

              <div
                v-if="createdUnit.barcode_image"
                class="qr-wrapper"
              >

                <img
                  :src="getBarcodeUrl(createdUnit.barcode_image)"
                  alt="QR Code Unit"
                  class="qr-image"
                />

              </div>


              <!-- ============================================ -->
              <!-- QR NUMBER -->
              <!-- ============================================ -->

              <div
                v-if="createdUnit.barcode"
                class="qr-number"
              >

                {{ createdUnit.barcode }}

              </div>


              <!-- ============================================ -->
              <!-- QR NOT FOUND -->
              <!-- ============================================ -->

              <div
                v-if="!createdUnit.barcode_image"
                class="alert alert-warning mt-3"
              >

                QR Code image tidak tersedia dari server.

              </div>


              <!-- ============================================ -->
              <!-- PRINT -->
              <!-- ============================================ -->

              <button
                v-if="createdUnit.barcode_image"
                type="button"
                class="btn btn-dark mt-3"
                @click="printBarcode"
              >

                <font-awesome-icon
                  :icon="['fas', 'print']"
                  class="me-2"
                />

                Cetak QR Code

              </button>

            </div>

          </div>

        </div>


        <!-- ================================================== -->
        <!-- FOTO UNIT -->
        <!-- ================================================== -->

        <div class="card mb-4">

          <div class="card-body">

            <h5 class="card-title mb-4">
              Foto Unit
            </h5>


            <!-- FILE INPUT -->

            <div class="mb-3">

              <label
                for="mediaInput"
                class="form-label"
              >
                Pilih Foto
              </label>


              <input
                id="mediaInput"
                @change="addGambar"
                type="file"
                class="form-control"
                accept="image/png,image/jpeg,image/jpg"
              />


              <small
                v-if="form.errors.fotos"
                class="text-danger"
              >
                {{ form.errors.fotos }}
              </small>


              <div class="form-text">
                Format JPG, JPEG, atau PNG. Maksimal 5 MB.
              </div>

            </div>


            <!-- ================================================== -->
            <!-- PREVIEW FOTO -->
            <!-- ================================================== -->

            <div
              v-if="prevImage.length > 0"
              class="mb-4"
            >

              <label class="form-label">
                Preview
              </label>


              <div class="d-flex flex-wrap gap-3">

                <div
                  v-for="(item, index) in prevImage"
                  :key="index"
                  class="image-preview-wrapper"
                >

                  <img
                    :src="item"
                    class="preview rounded border"
                    alt="Preview"
                  />


                  <button
                    type="button"
                    class="btn btn-sm btn-danger remove-image"
                    @click="removeImage(index)"
                  >

                    <font-awesome-icon
                      :icon="['fas', 'xmark']"
                    />

                  </button>

                </div>

              </div>

            </div>


            <!-- ================================================== -->
            <!-- BUTTON -->
            <!-- ================================================== -->

            <div class="d-flex gap-2">

              <button
                type="button"
                class="btn btn-primary"
                :disabled="
                  form.fotos.length === 0 ||
                  uploading
                "
                @click="submitPhoto"
              >

                <span
                  v-if="uploading"
                  class="spinner-border spinner-border-sm me-2"
                ></span>


                <font-awesome-icon
                  v-else
                  :icon="['fas', 'save']"
                  class="me-2"
                />


                {{ uploading ? 'Menyimpan...' : 'Simpan Foto' }}

              </button>


              <!-- NEW UNIT -->

              <button
                type="button"
                class="btn btn-secondary"
                @click="resetForm"
              >

                <font-awesome-icon
                  :icon="['fas', 'plus']"
                  class="me-2"
                />

                Tambah Unit Baru

              </button>

            </div>

          </div>

        </div>

      </div>

    </div>

  </NuxtLayout>
</template>


<script setup>

import {
  ref,
  onMounted
} from 'vue'

import { messageStore } from '~/stores/message'

import { userStore } from '~/stores/user'

import { windowStore } from '~/stores/window'


/* =========================================================
   STORE
========================================================= */

const window = windowStore()

const userInstance = userStore()

const userGet =
  userInstance.getUserData()


/* =========================================================
   ROUTE
========================================================= */

const route = useRoute()


/* =========================================================
   CONFIG
========================================================= */

const config =
  useRuntimeConfig()

const backendURL =
  config.public.backendURL


/* =========================================================
   STATE
========================================================= */

const loading = ref(false)

const uploading = ref(false)

const unitCreated = ref(false)


/* =========================================================
   CREATED UNIT
========================================================= */

const createdUnit = ref({

  id: null,

  berat: '',

  barcode: '',

  barcode_image: ''

})


/* =========================================================
   FORM
========================================================= */

const form = ref({

  berat: '',

  fotos: [],

  errors: {

    berat: '',

    fotos: ''

  }

})


/* =========================================================
   IMAGE PREVIEW
========================================================= */

const prevImage = ref([])


/* =========================================================
   ON MOUNTED
========================================================= */

onMounted(() => {

  window.loading = false

})


/* =========================================================
   GET QR CODE URL
========================================================= */

const getBarcodeUrl = (
  barcodeImage
) => {

  if (!barcodeImage) {

    return ''

  }


  /* Full URL */

  if (
    barcodeImage.startsWith(
      'http://'
    ) ||
    barcodeImage.startsWith(
      'https://'
    )
  ) {

    return barcodeImage

  }


  /* Relative URL */

  return (
    `${backendURL}${barcodeImage}`
  )

}


/* =========================================================
   CREATE UNIT
========================================================= */

const submit = async () => {

  /* RESET ERROR */

  form.value.errors = {

    berat: '',

    fotos: ''

  }


  /* VALIDATION */

  if (
    form.value.berat === '' ||
    form.value.berat === null
  ) {

    form.value.errors.berat =
      'Berat wajib diisi.'

    return

  }


  loading.value = true


  try {

    const data = {

      berat:
        Number(
          form.value.berat
        )

    }


    console.log(
      'Create unit:',
      data
    )


    /* ==========================================
       POST CREATE UNIT
    ========================================== */

    const response =
      await $fetch(

        `${backendURL}/api/units`,

        {

          method: 'POST',

          body: data

        }

      )


    console.log(
      'Create unit response:',
      response
    )


    /* ==========================================
       SIMPAN RESPONSE UNIT
    ========================================== */

    createdUnit.value = {

      id:
        response.id,

      berat:
        response.berat ??
        form.value.berat,

      barcode:
        response.barcode ??
        '',

      barcode_image:
        response.barcode_image ??
        response.barcodeImage ??
        ''

    }


    /* ==========================================
       STEP 2
    ========================================== */

    unitCreated.value = true


    /* ==========================================
       SUCCESS
    ========================================== */

    messageStore().status.success =
      'Unit berhasil dibuat. QR Code berhasil dibuat.'


    /* SCROLL TOP */

    document.documentElement.scrollTop = 0

    document.body.scrollTop = 0

  }

  catch (error) {

    console.error(
      'Create unit error:',
      error
    )


    if (error?.data) {

      form.value.errors = {

        ...form.value.errors,

        ...error.data

      }

    }

    else {

      form.value.errors.berat =
        'Gagal membuat unit.'

    }

  }

  finally {

    loading.value = false

  }

}


/* =========================================================
   ADD IMAGE
========================================================= */

const addGambar = (
  event
) => {

  const file =
    event.target.files?.[0]


  if (!file) {

    return

  }


  /* TYPE */

  const allowedTypes = [

    'image/jpeg',

    'image/jpg',

    'image/png'

  ]


  if (
    !allowedTypes.includes(
      file.type
    )
  ) {

    form.value.errors.fotos =
      'File harus berupa JPG, JPEG, atau PNG.'

    event.target.value = ''

    return

  }


  /* SIZE */

  if (
    file.size >
    5 * 1024 * 1024
  ) {

    form.value.errors.fotos =
      'Ukuran foto maksimal 5 MB.'

    event.target.value = ''

    return

  }


  form.value.errors.fotos = ''


  /* SAVE FILE */

  form.value.fotos.push(
    file
  )


  /* PREVIEW */

  const reader =
    new FileReader()


  reader.onload = (
    e
  ) => {

    prevImage.value.push(
      e.target.result
    )

  }


  reader.readAsDataURL(
    file
  )


  /* RESET INPUT */

  event.target.value = ''

}


/* =========================================================
   REMOVE IMAGE
========================================================= */

const removeImage = (
  index
) => {

  prevImage.value.splice(
    index,
    1
  )


  form.value.fotos.splice(
    index,
    1
  )

}


/* =========================================================
   UPLOAD PHOTO
========================================================= */

const submitPhoto = async () => {

  /* UNIT */

  if (!createdUnit.value.id) {

    form.value.errors.fotos =
      'ID unit tidak ditemukan.'

    return

  }


  /* PHOTO */

  if (
    form.value.fotos.length === 0
  ) {

    form.value.errors.fotos =
      'Silakan pilih foto terlebih dahulu.'

    return

  }


  uploading.value = true

  form.value.errors.fotos = ''


  try {

    const data =
      new FormData()


    data.append(
      'foto',
      form.value.fotos[0]
    )


    console.log(
      'Upload photo unit:',
      createdUnit.value.id
    )


    /* PUT */

    const response =
      await $fetch(

        `${backendURL}/api/units/${createdUnit.value.id}`,

        {

          method: 'PUT',

          body: data

        }

      )


    console.log(
      'Upload photo response:',
      response
    )


    /* SUCCESS */

    messageStore().status.success =
      'Foto unit berhasil disimpan!'


    /* RESET PHOTO */

    form.value.fotos = []

    prevImage.value = []

  }

  catch (error) {

    console.error(
      'Upload photo error:',
      error
    )


    if (error?.data) {

      form.value.errors = {

        ...form.value.errors,

        ...error.data

      }

    }

    else {

      form.value.errors.fotos =
        'Gagal menyimpan foto.'

    }

  }

  finally {

    uploading.value = false

  }

}


/* =========================================================
   PRINT QR CODE THERMAL 58MM
========================================================= */

const printBarcode = () => {

  if (
    !createdUnit.value?.barcode_image
  ) {

    return

  }


  /* ==========================================
     QR URL
  ========================================== */

  const barcodeUrl =
    getBarcodeUrl(
      createdUnit.value.barcode_image
    )


  /* ==========================================
     OPEN PRINT WINDOW
  ========================================== */

  const printWindow =
    globalThis.window.open(
      '',
      '_blank',
      'width=400,height=600'
    )


  if (!printWindow) {

    return

  }


  /* ==========================================
     PRINT HTML
  ========================================== */

  printWindow.document.write(`

    <!DOCTYPE html>

    <html>

    <head>

      <meta charset="UTF-8">

      <title>
        Print QR Code
      </title>


      <style>

        /* ======================================
           PAGE THERMAL 58MM
        ====================================== */

        @page {

          size: 58mm auto;

          margin: 0;

        }


        /* ======================================
           RESET
        ====================================== */

        * {

          box-sizing: border-box;

        }


        html,
        body {

          margin: 0;

          padding: 0;

          width: 58mm;

          background: #ffffff;

        }


        body {

          font-family: Arial, sans-serif;

          display: flex;

          justify-content: center;

        }


        /* ======================================
           LABEL
        ====================================== */

        .label {

          width: 58mm;

          padding-top: 1.5mm;

          padding-left: 2mm;

          padding-right: 2mm;

          padding-bottom: 3mm;

          display: flex;

          flex-direction: column;

          align-items: center;

          justify-content: flex-start;

          text-align: center;

        }


        /* ======================================
           QR CODE
        ====================================== */

        .qr {

          width: 52mm;

          height: 52mm;

          max-width: 100%;

          display: block;

          object-fit: contain;

          image-rendering: pixelated;

        }


        /* ======================================
           NOMOR BARCODE
        ====================================== */

        .number {

          margin-top: 1.5mm;

          font-size: 10pt;

          font-weight: bold;

          line-height: 1.2;

          letter-spacing: 0.5px;

          word-break: break-all;

        }


        /* ======================================
           INFORMASI
        ====================================== */

        .info {

          margin-top: 0.8mm;

          font-size: 8pt;

          line-height: 1.2;

        }


        /* ======================================
           PRINT
        ====================================== */

        @media print {

          html,
          body {

            width: 58mm;

            margin: 0;

            padding: 0;

          }


          .label {

            width: 58mm;

          }

        }

      </style>

    </head>


    <body>

      <div class="label">


        <!-- ==================================
             QR CODE
        ================================== -->

        <img
          class="qr"
          src="${barcodeUrl}"
          alt="QR Code"
          onload="window.print()"
        />


        <!-- ==================================
             NOMOR UNIT
        ================================== -->

        <div class="number">

          ${createdUnit.value.barcode}

        </div>


        <!-- ==================================
             UNIT ID
        ================================== -->

        <div class="info">

          ID: ${createdUnit.value.id}

        </div>


        <!-- ==================================
             BERAT
        ================================== -->

        <div class="info">

          Berat: ${createdUnit.value.berat}

        </div>


      </div>

    </body>

    </html>

  `)


  printWindow.document.close()

}


/* =========================================================
   RESET / NEW UNIT
========================================================= */

const resetForm = () => {

  form.value = {

    berat: '',

    fotos: [],

    errors: {

      berat: '',

      fotos: ''

    }

  }


  prevImage.value = []


  createdUnit.value = {

    id: null,

    berat: '',

    barcode: '',

    barcode_image: ''

  }


  unitCreated.value = false

}

</script>


<style scoped>

.breadcrumb-custom {

  list-style: none;

  margin: 0;

  padding: 0;

}


/* =========================================================
   QR CODE
========================================================= */

.qr-wrapper {

  width: 100%;

  display: flex;

  justify-content: center;

  align-items: center;

}


.qr-image {

  width: 550px;

  height: 550px;

  max-width: 100%;

  object-fit: contain;

  image-rendering: pixelated;

}


.qr-number {

  margin-top: 15px;

  font-size: 20px;

  font-weight: bold;

  letter-spacing: 2px;

}


/* =========================================================
   IMAGE PREVIEW
========================================================= */

.image-preview-wrapper {

  position: relative;

  display: inline-block;

}


.preview {

  width: 180px;

  height: 180px;

  object-fit: cover;

}


.remove-image {

  position: absolute;

  top: 5px;

  right: 5px;

}


/* =========================================================
   MOBILE
========================================================= */

@media (max-width: 580px) {

  .qr-image {

    width: 350px;

    height: 350px;

  }


  .preview {

    width: 140px;

    height: 140px;

  }

}

</style>
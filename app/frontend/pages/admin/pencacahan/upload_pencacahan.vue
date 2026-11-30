<template>
  <NuxtLayout name="sideadmin">

    <div class="container-fluid py-4">

      <!-- =====================================================
           BREADCRUMB
      ====================================================== -->

      <div class="d-flex align-items-center mb-4">

        <NuxtLink
          to="/admin/pencacahan?page=1"
          class="text-decoration-none text-muted"
        >
          Pencacahan
        </NuxtLink>

        <span class="mx-2 text-muted">
          /
        </span>

        <span class="fw-semibold">
          Upload Pencacahan
        </span>

      </div>


      <!-- =====================================================
           SUCCESS RESULT
      ====================================================== -->

      <div
        v-if="createdPencacahan"
        class="card border-0 shadow-sm"
      >

        <div class="card-body p-4">

          <!-- =================================================
               SUCCESS HEADER
          ================================================== -->

          <div class="success-header mb-4">

            <div class="success-icon">
              ✓
            </div>

            <div>

              <h4 class="mb-1">
                Pencacahan Berhasil Disimpan
              </h4>

              <p class="text-muted mb-0">
                Data pencacahan berhasil dibuat dan
                dikaitkan dengan unit.
              </p>

            </div>

          </div>


          <!-- =================================================
               RESULT
          ================================================== -->

          <div class="result-grid">

            <!-- ID -->

            <div class="result-item">

              <span class="result-label">
                ID Pencacahan
              </span>

              <span class="result-value">
                {{ createdPencacahan.id || '-' }}
              </span>

            </div>


            <!-- BARCODE PENCACAHAN -->

            <div class="result-item">

              <span class="result-label">
                Barcode Pencacahan
              </span>

              <span class="result-value barcode-text">
                {{ createdPencacahan.barcode || '-' }}
              </span>
                
            </div>


            <!-- BARCODE UNIT -->

            <div class="result-item">

              <span class="result-label">
                Barcode Unit
              </span>

              <span class="result-value barcode-text">
                {{ selectedUnit?.barcode || '-' }}
              </span>

            </div>


            <!-- BERAT UNIT -->

            <div class="result-item">

              <span class="result-label">
                Berat Unit
              </span>

              <span class="result-value">
                {{ formatBerat(selectedUnit?.berat) }}
              </span>

            </div>


            <!-- BERAT PENCACAHAN -->

            <div class="result-item">

              <span class="result-label">
                Berat Pencacahan
              </span>

              <span class="result-value">
                {{ formatBerat(createdPencacahan.berat) }}
              </span>

            </div>


            <!-- STATUS BERAT -->

            <div class="result-item">

              <span class="result-label">
                Status Berat
              </span>

              <span
                class="badge"
                :class="
                  createdPencacahan.berat_cocok
                    ? 'bg-success'
                    : 'bg-warning text-dark'
                "
              >

                {{
                  createdPencacahan.berat_cocok
                    ? 'Sesuai'
                    : 'Tidak Sesuai'
                }}

              </span>

            </div>

          </div>


          <!-- =================================================
               BARCODE PENCACAHAN
          ================================================== -->

          <div
            v-if="createdPencacahan.barcode_image"
            class="barcode-pencacahan-card mt-4"
          >

            <div class="barcode-pencacahan-header">

              <div>

                <h6 class="fw-semibold mb-1">
                  Barcode Pencacahan
                </h6>

                <p class="text-muted small mb-0">
                  Barcode pencacahan berhasil dibuat.
                </p>

              </div>

            </div>


            <!-- GAMBAR BARCODE -->

            <div class="barcode-pencacahan-wrapper">

              <img
                :src="
                  getFileUrl(
                    createdPencacahan.barcode_image
                  )
                "
                alt="Barcode Pencacahan"
                class="barcode-pencacahan-image"
              >

            </div>


            <!-- NOMOR BARCODE -->

            <div
              v-if="createdPencacahan.barcode"
              class="barcode-pencacahan-number"
            >
              {{ createdPencacahan.barcode }}
            </div>


            <!-- PRINT -->

            <div class="text-center mt-3">

              <button
                type="button"
                class="btn btn-dark"
                @click="printBarcodePencacahan"
              >

                <span class="me-2">
                  🖨️
                </span>

                Print Barcode

              </button>

            </div>

          </div>


          <!-- =================================================
               BARCODE BELUM TERSEDIA
          ================================================== -->

          <div
            v-else
            class="alert alert-warning mt-4"
          >
            Barcode pencacahan belum tersedia.
          </div>


          <!-- =================================================
               FOTO PENCACAHAN
               
               FOTO BARU MUNCUL SETELAH
               PENCACAHAN BERHASIL DISIMPAN
          ================================================== -->

          <div class="photo-upload-card mt-4">

            <div class="photo-upload-header">

              <div>

                <h6 class="fw-semibold mb-1">
                  Foto Pencacahan
                  <span class="text-muted">
                    (Opsional)
                  </span>
                </h6>

                <p class="text-muted small mb-0">
                  Pencacahan sudah tersimpan.
                  Anda dapat menambahkan foto sekarang.
                </p>

              </div>

              <div
                v-if="createdPencacahan.foto"
                class="badge bg-success"
              >
                Foto Sudah Tersimpan
              </div>

            </div>


            <!-- FOTO YANG SUDAH ADA -->

            <div
              v-if="createdPencacahan.foto"
              class="mt-3"
            >

              <img
                :src="
                  getFileUrl(
                    createdPencacahan.foto
                  )
                "
                class="result-photo"
                alt="Foto pencacahan"
              >

            </div>


            <!-- INPUT FOTO -->

            <div class="mt-3">

              <input
                ref="successFotoInput"
                type="file"
                class="form-control"
                accept="image/*"
                :disabled="uploadingFoto"
                @change="selectSuccessFoto"
              >

              <small class="text-muted">
                Format gambar yang diperbolehkan.
                Maksimal ukuran 10 MB.
              </small>

            </div>



            <!-- FOTO ERROR -->

            <div
              v-if="fotoErrorMessage"
              class="alert alert-danger mt-3 mb-0"
            >
              {{ fotoErrorMessage }}
            </div>


            <!-- FOTO SUCCESS -->

            <div
              v-if="fotoSuccessMessage"
              class="alert alert-success mt-3 mb-0"
            >
              {{ fotoSuccessMessage }}
            </div>


            <!-- FOTO BUTTON -->

            <div
              v-if="selectedFoto"
              class="d-flex gap-2 mt-3"
            >

              <button
                type="button"
                class="btn btn-success"
                :disabled="uploadingFoto"
                @click="submitFoto"
              >

                <span
                  v-if="uploadingFoto"
                  class="spinner-border spinner-border-sm me-2"
                ></span>

                {{
                  uploadingFoto
                    ? 'Menyimpan Foto...'
                    : 'Simpan Foto'
                }}

              </button>


              <button
                type="button"
                class="btn btn-outline-secondary"
                :disabled="uploadingFoto"
                @click="cancelSelectedFoto"
              >
                Batal
              </button>

            </div>

          </div>


          <!-- =================================================
               ACTION
          ================================================== -->

          <div class="d-flex gap-2 mt-4">

            <NuxtLink
              to="/admin/pencacahan?page=1"
              class="btn btn-outline-secondary"
            >
              Kembali
            </NuxtLink>

            <button
              type="button"
              class="btn btn-primary"
              @click="resetAll"
            >
              Pencacahan Baru
            </button>

          </div>

        </div>

      </div>


      <!-- =====================================================
           FORM
      ====================================================== -->

      <div
        v-else
        class="card border-0 shadow-sm"
      >

        <div class="card-body p-4">

          <!-- =================================================
               TITLE
          ================================================== -->

          <div class="mb-4">

            <h4 class="mb-1">
              Upload Pencacahan
            </h4>

            <p class="text-muted mb-0">
              Scan barcode unit terlebih dahulu,
              kemudian masukkan data pencacahan.
            </p>

          </div>


          <!-- =================================================
               ERROR
          ================================================== -->

          <div
            v-if="errorMessage"
            class="alert alert-danger"
          >
            {{ errorMessage }}
          </div>


          <!-- =================================================
               SUCCESS
          ================================================== -->

          <div
            v-if="successMessage"
            class="alert alert-success"
          >
            {{ successMessage }}
          </div>


          <!-- =================================================
               STEP 1
          ================================================== -->

          <div class="step-card">

            <div class="step-header">

              <div class="step-number">
                1
              </div>

              <div>

                <h5 class="mb-1">
                  Scan Barcode Unit
                </h5>

                <p class="text-muted mb-0">
                  Scan barcode EAN-13 pada unit
                  atau masukkan barcode secara manual.
                </p>

              </div>

            </div>


            <!-- =================================================
                 SCANNER
            ================================================== -->

            <div
              class="scanner-wrapper"
              :class="{
                'scanner-hidden':
                  !scannerActive
              }"
            >

              <div
                id="barcode-reader"
                class="barcode-reader"
              ></div>


              <div class="scanner-overlay">

                <div class="scanner-box">

                  <div class="corner top-left"></div>

                  <div class="corner top-right"></div>

                  <div class="corner bottom-left"></div>

                  <div class="corner bottom-right"></div>

                  <div class="scanner-line"></div>

                </div>

              </div>


              <div class="scanner-hint">

                Arahkan barcode EAN-13
                ke kotak scan

              </div>

            </div>


            <!-- =================================================
                 SCANNER ERROR
            ================================================== -->

            <div
              v-if="scannerError"
              class="alert alert-warning mt-3"
            >
              {{ scannerError }}
            </div>


            <!-- =================================================
                 CAMERA BUTTON
            ================================================== -->

            <div class="scanner-actions">

              <button
                v-if="!scannerActive"
                type="button"
                class="btn btn-primary"
                :disabled="searchingUnit"
                @click="startScanner"
              >

                <span class="me-2">
                  📷
                </span>

                Scan dengan Kamera

              </button>


              <button
                v-else
                type="button"
                class="btn btn-danger"
                @click="stopScanner"
              >

                ■ Stop Scanner

              </button>

            </div>


            <!-- =================================================
                 MANUAL INPUT
            ================================================== -->

            <div class="manual-scan">

              <div class="divider">
                <span>ATAU</span>
              </div>


              <label class="form-label fw-semibold">
                Barcode Unit
              </label>


              <div class="input-group">

                <input
                  v-model.trim="barcodeInput"
                  type="text"
                  class="form-control"
                  placeholder="Contoh: 8991234567890"
                  autocomplete="off"
                  :disabled="searchingUnit"
                  @keyup.enter="searchUnit"
                >


                <button
                  type="button"
                  class="btn btn-primary"
                  :disabled="
                    !barcodeInput ||
                    searchingUnit
                  "
                  @click="searchUnit"
                >

                  <span
                    v-if="searchingUnit"
                    class="spinner-border spinner-border-sm me-2"
                  ></span>

                  {{
                    searchingUnit
                      ? 'Mencari...'
                      : 'Cari Unit'
                  }}

                </button>

              </div>


              <small class="text-muted">
                Barcode unit harus sesuai dengan
                barcode yang tersimpan di database.
              </small>

            </div>

          </div>


          <!-- =================================================
               STEP 2
          ================================================== -->

          <div
            v-if="selectedUnit"
            class="step-card mt-4"
          >

            <div class="step-header">

              <div class="step-number">
                2
              </div>

              <div>

                <h5 class="mb-1">
                  Unit Ditemukan
                </h5>

                <p class="text-muted mb-0">
                  Pastikan unit yang ditemukan
                  sudah benar.
                </p>

              </div>

            </div>


            <div class="unit-result">

              <!-- FOTO UNIT -->

              <div
                v-if="selectedUnit.foto"
                class="unit-photo-wrapper"
              >

                <img
                  :src="
                    getFileUrl(
                      selectedUnit.foto
                    )
                  "
                  class="unit-photo"
                  alt="Foto unit"
                >

              </div>


              <!-- INFO UNIT -->

              <div class="unit-info">

                <div class="unit-info-row">

                  <span class="unit-label">
                    ID
                  </span>

                  <span class="unit-value">
                    {{ selectedUnit.id || '-' }}
                  </span>

                </div>


                <div class="unit-info-row">

                  <span class="unit-label">
                    Barcode
                  </span>

                  <span class="unit-value barcode-text">
                    {{ selectedUnit.barcode || '-' }}
                  </span>

                </div>


                <div class="unit-info-row">

                  <span class="unit-label">
                    Berat Unit
                  </span>

                  <span class="unit-value">
                    {{
                      formatBerat(
                        selectedUnit.berat
                      )
                    }}
                  </span>

                </div>

              </div>

            </div>


            <div class="mt-3">

              <button
                type="button"
                class="btn btn-outline-danger btn-sm"
                @click="resetUnit"
              >
                Ganti Unit
              </button>

            </div>

          </div>


          <!-- =================================================
               STEP 3
          ================================================== -->

          <div
            v-if="selectedUnit"
            class="step-card mt-4"
          >

            <div class="step-header">

              <div class="step-number">
                3
              </div>

              <div>

                <h5 class="mb-1">
                  Data Pencacahan
                </h5>

                <p class="text-muted mb-0">
                  Masukkan hasil pencacahan untuk
                  unit tersebut.
                </p>

              </div>

            </div>


            <form
              @submit.prevent="submitPencacahan"
            >

              <!-- =================================================
                   BERAT
              ================================================== -->

              <div class="mb-4">

                <label
                  for="berat"
                  class="form-label fw-semibold"
                >

                  Berat Pencacahan

                  <span class="text-danger">
                    *
                  </span>

                </label>


                <div class="input-group">

                  <input
                    id="berat"
                    v-model="form.berat"
                    type="number"
                    min="0"
                    step="0.01"
                    class="form-control"
                    placeholder="Masukkan berat"
                    required
                    :disabled="submitting"
                  >

                  <span class="input-group-text">
                    kg
                  </span>

                </div>


                <small class="text-muted">

                  Berat unit:

                  <strong>
                    {{
                      formatBerat(
                        selectedUnit.berat
                      )
                    }}
                  </strong>

                </small>

              </div>


              <!-- =================================================
                   SUBMIT
              ================================================== -->

              <div
                class="d-flex justify-content-end gap-2"
              >

                <button
                  type="button"
                  class="btn btn-outline-secondary"
                  :disabled="submitting"
                  @click="resetUnit"
                >
                  Batal
                </button>


                <button
                  type="submit"
                  class="btn btn-success"
                  :disabled="
                    submitting ||
                    !form.berat
                  "
                >

                  <span
                    v-if="submitting"
                    class="spinner-border spinner-border-sm me-2"
                  ></span>

                  {{
                    submitting
                      ? 'Menyimpan...'
                      : 'Simpan Pencacahan'
                  }}

                </button>

              </div>

            </form>

          </div>

        </div>

      </div>

    </div>

  </NuxtLayout>
</template>


<script setup>

import {
  ref,
  nextTick,
  onBeforeUnmount
} from 'vue'

import {
  Html5Qrcode,
  Html5QrcodeSupportedFormats
} from 'html5-qrcode'


/* ================================================================
   CONFIG
================================================================ */

const config =
  useRuntimeConfig()

const backendURL =
  config.public.backendURL


/* ================================================================
   STATE
================================================================ */

const barcodeInput =
  ref('')

const selectedUnit =
  ref(null)

const createdPencacahan =
  ref(null)

const searchingUnit =
  ref(false)

const submitting =
  ref(false)

const errorMessage =
  ref('')

const successMessage =
  ref('')


/* ================================================================
   FORM
================================================================ */

const form =
  ref({

    berat: ''

  })


/* ================================================================
   FOTO SETELAH SUCCESS
================================================================ */

const successFotoInput =
  ref(null)

const selectedFoto =
  ref(null)

const successFotoPreview =
  ref(null)

const uploadingFoto =
  ref(false)

const fotoSuccessMessage =
  ref('')

const fotoErrorMessage =
  ref('')


/* ================================================================
   SCANNER
================================================================ */

const scannerElementId =
  'barcode-reader'

const html5QrCode =
  ref(null)

const scannerActive =
  ref(false)

const scannerError =
  ref('')

const scanProcessing =
  ref(false)


/*
 * Barcode yang digunakan EAN-13
 */

const supportedFormats = [

  Html5QrcodeSupportedFormats.EAN_13

]


/* ================================================================
   START SCANNER
================================================================ */

const startScanner =
  async () => {

    if (
      scannerActive.value
    ) {

      return

    }


    errorMessage.value =
      ''

    scannerError.value =
      ''

    scanProcessing.value =
      false


    try {

      await nextTick()


      const element =
        document.getElementById(
          scannerElementId
        )


      if (!element) {

        throw new Error(
          'Element #barcode-reader tidak ditemukan.'
        )

      }


      /*
       * Cleanup scanner lama
       */

      if (
        html5QrCode.value
      ) {

        try {

          await html5QrCode.value.stop()

        } catch {}

        try {

          await html5QrCode.value.clear()

        } catch {}

        html5QrCode.value =
          null

      }


      /*
       * Buat scanner
       */

      html5QrCode.value =
        new Html5Qrcode(
          scannerElementId,
          {
            formatsToSupport:
              supportedFormats,

            verbose: false
          }
        )


      scannerActive.value =
        true


      await nextTick()


      /*
       * Start camera
       */

      await html5QrCode.value.start(

        {
          facingMode:
            'environment'
        },

        {

          fps: 15,

          qrbox: (
            viewfinderWidth,
            viewfinderHeight
          ) => {

            const width =
              Math.floor(
                viewfinderWidth * 0.90
              )

            const height =
              Math.min(
                180,
                Math.floor(
                  viewfinderHeight * 0.35
                )
              )

            return {

              width,

              height

            }

          },

          disableFlip:
            false

        },


        /*
         * SUCCESS
         */

        async (
          decodedText,
          decodedResult
        ) => {

          console.log(
            '===================================='
          )

          console.log(
            'BARCODE TERDETEKSI!'
          )

          console.log(
            'BARCODE:',
            decodedText
          )

          console.log(
            'RESULT:',
            decodedResult
          )

          console.log(
            '===================================='
          )


          if (
            scanProcessing.value
          ) {

            return

          }


          scanProcessing.value =
            true


          const barcode =
            String(
              decodedText || ''
            ).trim()


          if (!barcode) {

            scanProcessing.value =
              false

            return

          }


          barcodeInput.value =
            barcode


          await stopScanner()


          await searchUnit()


          scanProcessing.value =
            false

        },


        /*
         * FRAME BELUM TERBACA
         */

        () => {}

      )

    } catch (error) {

      console.error(
        'Scanner error:',
        error
      )


      scannerActive.value =
        false


      let text =
        error?.message ||
        String(error)


      if (
        text.includes(
          'Permission'
        ) ||
        text.includes(
          'NotAllowed'
        )
      ) {

        text =
          'Akses kamera ditolak. Izinkan kamera pada browser.'

      }

      else if (
        text.includes(
          'NotFound'
        )
      ) {

        text =
          'Kamera tidak ditemukan.'

      }

      else if (
        text.includes(
          'NotReadable'
        )
      ) {

        text =
          'Kamera sedang digunakan aplikasi lain.'

      }


      scannerError.value =
        `Scanner gagal: ${text}`


      if (
        html5QrCode.value
      ) {

        try {

          await html5QrCode.value.clear()

        } catch {}

        html5QrCode.value =
          null

      }

    }

  }


/* ================================================================
   STOP SCANNER
================================================================ */

const stopScanner =
  async () => {

    scannerActive.value =
      false


    if (
      !html5QrCode.value
    ) {

      return

    }


    try {

      await html5QrCode.value.stop()

    } catch (error) {

      console.warn(
        'Scanner stop:',
        error
      )

    }


    try {

      await html5QrCode.value.clear()

    } catch (error) {

      console.warn(
        'Scanner clear:',
        error
      )

    }


    html5QrCode.value =
      null

  }


/* ================================================================
   SEARCH UNIT
================================================================ */

const searchUnit =
  async () => {

    const barcode =
      String(
        barcodeInput.value || ''
      ).trim()


    if (!barcode) {

      errorMessage.value =
        'Masukkan atau scan barcode unit terlebih dahulu.'

      return

    }


    searchingUnit.value =
      true

    errorMessage.value =
      ''

    successMessage.value =
      ''


    try {

      const response =
        await $fetch(

          `${backendURL}/api/pencacahan/unit/barcode/${encodeURIComponent(
            barcode
          )}`,

          {
            method: 'GET'
          }

        )


      const unit =
        response?.data ||
        response


      if (!unit) {

        selectedUnit.value =
          null

        errorMessage.value =
          'Unit dengan barcode tersebut tidak ditemukan.'

        return

      }

      console.log(unit)


      selectedUnit.value =
        unit


      successMessage.value =
        'Unit berhasil ditemukan.'


      await nextTick()

      console.log(
        unit._id
      )


      setTimeout(() => {

        document
          .querySelector(
            '.unit-result'
          )
          ?.scrollIntoView({

            behavior:
              'smooth',

            block:
              'center'

          })

      }, 100)


    } catch (error) {

      console.error(
        'Search unit error:',
        error
      )


      selectedUnit.value =
        null


      errorMessage.value =
        error?.data?.message ||
        error?.response?._data?.message ||
        'Unit tidak ditemukan atau terjadi kesalahan saat mencari unit.'

    } finally {

      searchingUnit.value =
        false

    }

  }


/* ================================================================
   RESET UNIT
================================================================ */

const resetUnit =
  async () => {

    await stopScanner()


    selectedUnit.value =
      null


    barcodeInput.value =
      ''


    form.value.berat =
      ''


    errorMessage.value =
      ''

    successMessage.value =
      ''

    scannerError.value =
      ''

    scanProcessing.value =
      false

  }


/* ================================================================
   SUBMIT PENCACAHAN
   FOTO TIDAK DIKIRIM DI SINI
================================================================ */

const submitPencacahan =
  async () => {

    errorMessage.value =
      ''

    successMessage.value =
      ''


    /*
     * Unit wajib
     */

    if (
      !selectedUnit.value
    ) {

      errorMessage.value =
        'Silakan scan barcode unit terlebih dahulu.'

      return

    }


    /*
     * Berat
     */

    const berat =
      Number(
        form.value.berat
      )


    if (
      !Number.isFinite(
        berat
      ) ||
      berat < 0
    ) {

      errorMessage.value =
        'Berat pencacahan tidak valid.'

      return

    }


    /*
     * ID unit
     */

    if (
      !selectedUnit.value.barcode
    ) {

      errorMessage.value =
        'ID unit tidak ditemukan.'

      return

    }


    submitting.value =
      true


    try {

      const data =
        new FormData()


      /*
       * UNIT
       */

      data.append(
        'unit_barcode',
        String(
          selectedUnit.value.barcode
        )
      )


      /*
       * BERAT
       */

      data.append(
        'berat',
        String(
          berat
        )
      )


      /*
       * PENTING:
       *
       * Tidak ada:
       *
       * data.append('foto', ...)
       *
       * karena foto akan diupload
       * setelah pencacahan berhasil.
       */


      const response =
        await $fetch(

          `${backendURL}/api/pencacahan`,

          {

            method:
              'POST',

            body:
              data

          }

        )


      /*
       * Response
       */

      const result =
        response?.data ||
        response


      createdPencacahan.value =
        result

      console.log(createdPencacahan.value)
      successMessage.value =
        'Pencacahan berhasil disimpan.'


      await stopScanner()


      /*
       * Scroll ke atas
       */

      await nextTick()


      if (
        typeof window !==
        'undefined'
      ) {

        window.scrollTo({

          top:
            0,

          behavior:
            'smooth'

        })

      }

    } catch (error) {

      console.error(
        'Submit pencacahan error:',
        error
      )


      errorMessage.value =
        error?.data?.message ||
        error?.response?._data?.message ||
        'Gagal menyimpan pencacahan.'

    } finally {

      submitting.value =
        false

    }

  }


/* ================================================================
   PILIH FOTO SETELAH SUCCESS
================================================================ */

const selectSuccessFoto =
  (event) => {

    const file =
      event?.target?.files?.[0]


    if (!file) {

      return

    }


    fotoErrorMessage.value =
      ''

    fotoSuccessMessage.value =
      ''


    /*
     * Validasi tipe
     */

    if (
      !file.type.startsWith(
        'image/'
      )
    ) {

      fotoErrorMessage.value =
        'File yang dipilih harus berupa gambar.'

      if (
        successFotoInput.value
      ) {

        successFotoInput.value.value =
          ''

      }

      return

    }


    /*
     * Maksimal 10 MB
     */

    const maxSize =
      10 * 1024 * 1024


    if (
      file.size >
      maxSize
    ) {

      fotoErrorMessage.value =
        'Ukuran foto maksimal 10 MB.'

      if (
        successFotoInput.value
      ) {

        successFotoInput.value.value =
          ''

      }

      return

    }


    /*
     * Hapus preview lama
     */

    if (
      successFotoPreview.value
    ) {

      URL.revokeObjectURL(
        successFotoPreview.value
      )

    }


    selectedFoto.value =
      file


    successFotoPreview.value =
      URL.createObjectURL(
        file
      )

  }


/* ================================================================
   SUBMIT FOTO
================================================================ */

const submitFoto =
  async () => {

    fotoErrorMessage.value =
      ''

    fotoSuccessMessage.value =
      ''


    /*
     * File wajib
     */

    if (
      !selectedFoto.value
    ) {

      fotoErrorMessage.value =
        'Pilih foto terlebih dahulu.'

      return

    }


    /*
     * ID pencacahan wajib
     */

    if (
      !createdPencacahan.value?.id
    ) {

      fotoErrorMessage.value =
        'ID pencacahan tidak ditemukan.'

      return

    }


    uploadingFoto.value =
      true


    try {

      const data =
        new FormData()


      data.append(
        'foto',
        selectedFoto.value

      )

      data.append(
        'berat',
        form.value.berat
        
      )
      /*
       * PATCH FOTO
       */

      const response =
        await $fetch(

          `${backendURL}/api/pencacahan/${createdPencacahan.value.id}`,

          {

            method:
              'PUT',

            body:
              data

          }

        )


      const result =
        response?.data ||
        response


      /*
       * Update object pencacahan
       */

      createdPencacahan.value =
        {
          ...createdPencacahan.value,
          ...result
        }


      fotoSuccessMessage.value =
        'Foto pencacahan berhasil disimpan.'


      /*
       * File baru sudah tersimpan
       */

      selectedFoto.value =
        null


      /*
       * Input dikosongkan
       */

      if (
        successFotoInput.value
      ) {

        successFotoInput.value.value =
          ''

      }

    } catch (error) {

      console.error(
        'Upload foto error:',
        error
      )


      fotoErrorMessage.value =
        error?.data?.message ||
        error?.response?._data?.message ||
        'Gagal menyimpan foto pencacahan.'

    } finally {

      uploadingFoto.value =
        false

    }

  }


/* ================================================================
   CANCEL FOTO
================================================================ */

const cancelSelectedFoto =
  () => {

    if (
      successFotoPreview.value
    ) {

      URL.revokeObjectURL(
        successFotoPreview.value
      )

    }


    selectedFoto.value =
      null


    successFotoPreview.value =
      null


    fotoErrorMessage.value =
      ''


    if (
      successFotoInput.value
    ) {

      successFotoInput.value.value =
        ''

    }

  }


/* ================================================================
   PRINT BARCODE PENCACAHAN
================================================================ */

const printBarcodePencacahan =
  () => {

    const barcodeImage =
      createdPencacahan.value?.barcode_image


    if (!barcodeImage) {

      alert(
        'Gambar QR Code pencacahan tidak tersedia.'
      )

      return

    }


    const barcodeUrl =
      getFileUrl(
        barcodeImage
      )


    const barcode =
      createdPencacahan.value?.barcode ||
      '-'


    const unitBarcode =
      createdPencacahan.value?.unit_barcode ||
      selectedUnit.value?.barcode ||
      '-'


    const berat =
      createdPencacahan.value?.berat ??
      '-'


    /*
     * Pastikan browser client
     */

    if (
      typeof window ===
      'undefined'
    ) {

      return

    }


    /*
     * Buka window print
     */

    const printWindow =
      window.open(
        '',
        '_blank',
        'width=400,height=700'
      )


    if (!printWindow) {

      alert(
        'Popup diblokir browser. Izinkan popup untuk mencetak QR Code.'
      )

      return

    }


    /*
     * HTML PRINT
     */

    printWindow.document.write(`

      <!DOCTYPE html>

      <html>

      <head>

        <meta charset="UTF-8">

        <title>
          Cetak QR Code ${barcode}
        </title>


        <style>

          /* ==================================================
             PAPER THERMAL 58mm
          ================================================== */

          @page {

            size:
              58mm auto;

            margin:
              0;

          }


          * {

            box-sizing:
              border-box;

          }


          html,
          body {

            margin:
              0;

            padding:
              0;

            width:
              58mm;

            background:
              #ffffff;

          }


          body {

            font-family:
              Arial,
              sans-serif;

            display:
              flex;

            justify-content:
              center;

          }


          /* ==================================================
             LABEL
          ================================================== */

          .label {

            width:
              58mm;

            padding-top:
              1.5mm;

            padding-left:
              2mm;

            padding-right:
              2mm;

            padding-bottom:
              3mm;

            display:
              flex;

            flex-direction:
              column;

            align-items:
              center;

            justify-content:
              flex-start;

            text-align:
              center;

          }


          /* ==================================================
             QR CODE
             SAMA BESAR DENGAN QR UNIT
          ================================================== */

          .qr {

            width:
              52mm;

            height:
              52mm;

            max-width:
              100%;

            display:
              block;

            object-fit:
              contain;

            image-rendering:
              pixelated;

          }


          /* ==================================================
             NOMOR BARCODE
          ================================================== */

          .barcode-number {

            margin-top:
              1.5mm;

            font-size:
              10pt;

            font-weight:
              bold;

            line-height:
              1.2;

            letter-spacing:
              0.5px;

            text-align:
              center;

            word-break:
              break-all;

          }


          /* ==================================================
             INFO
          ================================================== */

          .info {

            margin-top:
              0.8mm;

            font-size:
              8pt;

            line-height:
              1.2;

            text-align:
              center;

          }


          /* ==================================================
             PRINT
          ================================================== */

          @media print {

            html,
            body {

              width:
                58mm;

              margin:
                0;

              padding:
                0;

            }


            .label {

              width:
                58mm;

            }

          }

        </style>

      </head>


      <body>

        <div class="label">


          <!-- ================================================
               QR CODE
          ================================================= -->

          <img
            class="qr"
            src="${barcodeUrl}"
            alt="QR Code Pencacahan"
          >


          <!-- ================================================
               BARCODE NUMBER
          ================================================= -->

          <div class="barcode-number">
            ${barcode}
          </div>


          <!-- ================================================
               UNIT
          ================================================= -->

          <div class="info">
            Unit: ${unitBarcode}
          </div>


          <!-- ================================================
               BERAT
          ================================================= -->

          <div class="info">
            Berat: ${berat}
          </div>


        </div>


        <script>

          const qrImage =
            document.querySelector(".qr");


          qrImage.onload =
            function () {

              setTimeout(
                function () {

                  window.print();

                },
                300
              );

            };


          qrImage.onerror =
            function () {

              alert(
                "QR Code gagal dimuat."
              );

            };


        <\/script>


      </body>

      </html>

    `)


    printWindow.document.close()

  }


/* ================================================================
   RESET ALL
================================================================ */

const resetAll =
  async () => {

    await stopScanner()


    /*
     * Cleanup preview foto
     */

    if (
      successFotoPreview.value
    ) {

      URL.revokeObjectURL(
        successFotoPreview.value
      )

    }


    selectedUnit.value =
      null


    createdPencacahan.value =
      null


    barcodeInput.value =
      ''


    form.value = {

      berat: ''

    }


    selectedFoto.value =
      null


    successFotoPreview.value =
      null


    fotoSuccessMessage.value =
      ''

    fotoErrorMessage.value =
      ''


    if (
      successFotoInput.value
    ) {

      successFotoInput.value.value =
        ''

    }


    errorMessage.value =
      ''

    successMessage.value =
      ''

    scannerError.value =
      ''

    scanProcessing.value =
      false


    if (
      typeof window !==
      'undefined'
    ) {

      window.scrollTo({

        top:
          0,

        behavior:
          'smooth'

      })

    }

  }


/* ================================================================
   FILE URL
================================================================ */

const getFileUrl =
  (path) => {

    if (!path) {

      return ''

    }


    /*
     * Kalau backend sudah memberikan URL lengkap
     */

    if (
      path.startsWith(
        'http://'
      ) ||
      path.startsWith(
        'https://'
      )
    ) {

      return path

    }


    /*
     * Relative path
     */

    const cleanPath =
      path.startsWith('/')
        ? path
        : `/${path}`


    return (
      `${backendURL}${cleanPath}`
    )

  }


/* ================================================================
   FORMAT BERAT
================================================================ */

const formatBerat =
  (value) => {

    if (
      value === null ||
      value === undefined ||
      value === ''
    ) {

      return '-'

    }


    const number =
      Number(value)


    if (
      !Number.isFinite(
        number
      )
    ) {

      return '-'

    }


    return (
      `${number.toLocaleString(
        'id-ID',
        {
          minimumFractionDigits:
            0,

          maximumFractionDigits:
            2
        }
      )} kg`
    )

  }


/* ================================================================
   CLEANUP
================================================================ */

onBeforeUnmount(
  async () => {

    await stopScanner()


    if (
      successFotoPreview.value
    ) {

      URL.revokeObjectURL(
        successFotoPreview.value
      )

    }

  }
)

</script>


<style scoped>

/* ================================================================
   GENERAL
================================================================ */

.card {

  border-radius:
    14px;

}


.step-card {

  border:
    1px solid
    #e5e7eb;

  border-radius:
    14px;

  padding:
    24px;

  background:
    #fff;

}


/* ================================================================
   STEP HEADER
================================================================ */

.step-header {

  display:
    flex;

  align-items:
    flex-start;

  gap:
    14px;

  margin-bottom:
    24px;

}


.step-number {

  width:
    38px;

  height:
    38px;

  min-width:
    38px;

  border-radius:
    50%;

  display:
    flex;

  align-items:
    center;

  justify-content:
    center;

  background:
    #0d6efd;

  color:
    #fff;

  font-size:
    16px;

  font-weight:
    700;

}


/* ================================================================
   SCANNER
================================================================ */

.scanner-wrapper {

  position:
    relative;

  width:
    100%;

  min-height:
    300px;

  border-radius:
    12px;

  overflow:
    hidden;

  background:
    #000;

  border:
    2px solid
    #0d6efd;

}


.scanner-hidden {

  display:
    none;

}


.barcode-reader {

  width:
    100%;

  min-height:
    300px;

  background:
    #000;

}


.barcode-reader :deep(video) {

  width:
    100% !important;

  height:
    100% !important;

  min-height:
    300px;

  display:
    block;

  object-fit:
    cover;

}


/* ================================================================
   HTML5 QR CODE UI
================================================================ */

.barcode-reader :deep(
  #qr-shaded-region
) {

  border:
    0 !important;

}


.barcode-reader :deep(
  #qr-shaded-region > div
) {

  border-color:
    #00ff00 !important;

}


/* ================================================================
   SCANNER OVERLAY
================================================================ */

.scanner-overlay {

  position:
    absolute;

  top:
    0;

  left:
    0;

  right:
    0;

  bottom:
    0;

  pointer-events:
    none;

  z-index:
    10;

}


.scanner-box {

  position:
    absolute;

  left:
    5%;

  right:
    5%;

  top:
    32%;

  height:
    36%;

  border-radius:
    8px;

}


/* ================================================================
   CORNERS
================================================================ */

.corner {

  position:
    absolute;

  width:
    30px;

  height:
    30px;

  border-color:
    #00ff00;

  border-style:
    solid;

}


.top-left {

  left:
    0;

  top:
    0;

  border-width:
    4px
    0
    0
    4px;

}


.top-right {

  right:
    0;

  top:
    0;

  border-width:
    4px
    4px
    0
    0;

}


.bottom-left {

  left:
    0;

  bottom:
    0;

  border-width:
    0
    0
    4px
    4px;

}


.bottom-right {

  right:
    0;

  bottom:
    0;

  border-width:
    0
    4px
    4px
    0;

}


/* ================================================================
   SCANNER LINE
================================================================ */

.scanner-line {

  position:
    absolute;

  left:
    0;

  right:
    0;

  top:
    50%;

  height:
    2px;

  background:
    #00ff00;

  box-shadow:
    0 0 8px #00ff00;

  animation:
    scannerMove
    2s
    infinite
    ease-in-out;

}


@keyframes scannerMove {

  0% {
    top: 15%;
  }

  50% {
    top: 85%;
  }

  100% {
    top: 15%;
  }

}


/* ================================================================
   SCANNER HINT
================================================================ */

.scanner-hint {

  position:
    absolute;

  left:
    50%;

  bottom:
    14px;

  transform:
    translateX(-50%);

  background:
    rgba(
      0,
      0,
      0,
      0.75
    );

  color:
    white;

  padding:
    8px 16px;

  border-radius:
    20px;

  font-size:
    13px;

  white-space:
    nowrap;

  pointer-events:
    none;

  z-index:
    20;

}


/* ================================================================
   SCANNER ACTION
================================================================ */

.scanner-actions {

  margin-top:
    16px;

}


/* ================================================================
   MANUAL SCAN
================================================================ */

.manual-scan {

  margin-top:
    20px;

}


.divider {

  display:
    flex;

  align-items:
    center;

  gap:
    12px;

  margin:
    18px 0;

}


.divider::before,
.divider::after {

  content:
    '';

  height:
    1px;

  flex:
    1;

  background:
    #e5e7eb;

}


.divider span {

  color:
    #9ca3af;

  font-size:
    12px;

  font-weight:
    600;

}


/* ================================================================
   UNIT
================================================================ */

.unit-result {

  display:
    flex;

  gap:
    24px;

  padding:
    20px;

  background:
    #f8fafc;

  border:
    1px solid
    #e5e7eb;

  border-radius:
    12px;

}


.unit-photo-wrapper {

  width:
    180px;

  min-width:
    180px;

}


.unit-photo {

  width:
    180px;

  height:
    180px;

  object-fit:
    cover;

  border-radius:
    10px;

  border:
    1px solid
    #ddd;

}


.unit-info {

  flex:
    1;

}


.unit-info-row {

  display:
    flex;

  padding:
    12px 0;

  border-bottom:
    1px solid
    #e5e7eb;

}


.unit-info-row:last-child {

  border-bottom:
    none;

}


.unit-label {

  width:
    140px;

  color:
    #6b7280;

  font-size:
    14px;

}


.unit-value {

  flex:
    1;

  font-weight:
    600;

  word-break:
    break-word;

}


.barcode-text {

  font-family:
    'Courier New',
    monospace;

  letter-spacing:
    1px;

}


/* ================================================================
   BARCODE PENCACAHAN
================================================================ */

.barcode-pencacahan-card {

  padding:
    20px;

  border:
    1px solid
    #e5e7eb;

  border-radius:
    12px;

  background:
    #f8fafc;

}


.barcode-pencacahan-header {

  margin-bottom:
    16px;

}


.barcode-pencacahan-wrapper {

  width:
    100%;

  min-height:
    180px;

  display:
    flex;

  align-items:
    center;

  justify-content:
    center;

  padding:
    20px;

  background:
    #fff;

  border:
    1px solid
    #e5e7eb;

  border-radius:
    10px;

}


.barcode-pencacahan-image {

  width:
    350px;

  max-width:
    100%;

  height:
    auto;

  object-fit:
    contain;

}


.barcode-pencacahan-number {

  margin-top:
    12px;

  text-align:
    center;

  font-family:
    'Courier New',
    monospace;

  font-size:
    20px;

  font-weight:
    700;

  letter-spacing:
    2px;

}


/* ================================================================
   PHOTO UPLOAD
================================================================ */

.photo-upload-card {

  padding:
    20px;

  border:
    1px solid
    #e5e7eb;

  border-radius:
    12px;

  background:
    #f8fafc;

}


.photo-upload-header {

  display:
    flex;

  align-items:
    center;

  justify-content:
    space-between;

  gap:
    16px;

}


/* ================================================================
   PHOTO PREVIEW
================================================================ */

.photo-preview-wrapper {

  position:
    relative;

  display:
    inline-block;

}


.photo-preview {

  display:
    block;

  width:
    260px;

  height:
    260px;

  object-fit:
    cover;

  border-radius:
    12px;

  border:
    1px solid
    #ddd;

}


/* ================================================================
   RESULT PHOTO
================================================================ */

.result-photo {

  width:
    260px;

  height:
    260px;

  object-fit:
    cover;

  border-radius:
    12px;

  border:
    1px solid
    #ddd;

}


/* ================================================================
   SUCCESS
================================================================ */

.success-header {

  display:
    flex;

  align-items:
    center;

  gap:
    16px;

  padding:
    20px;

  background:
    #f0fdf4;

  border:
    1px solid
    #bbf7d0;

  border-radius:
    12px;

}


.success-icon {

  width:
    48px;

  height:
    48px;

  min-width:
    48px;

  display:
    flex;

  align-items:
    center;

  justify-content:
    center;

  border-radius:
    50%;

  background:
    #198754;

  color:
    white;

  font-size:
    24px;

  font-weight:
    700;

}


/* ================================================================
   RESULT
================================================================ */

.result-grid {

  display:
    grid;

  grid-template-columns:
    repeat(
      2,
      minmax(
        0,
        1fr
      )
    );

  gap:
    16px;

}


.result-item {

  padding:
    16px;

  border:
    1px solid
    #e5e7eb;

  border-radius:
    10px;

  background:
    #fafafa;

}


.result-label {

  display:
    block;

  margin-bottom:
    6px;

  color:
    #6b7280;

  font-size:
    13px;

}


.result-value {

  display:
    block;

  font-weight:
    600;

  word-break:
    break-word;

}


/* ================================================================
   MOBILE
================================================================ */

@media (
  max-width:
  768px
) {

  .step-card {

    padding:
      16px;

  }


  .scanner-wrapper {

    min-height:
      260px;

  }


  .barcode-reader {

    min-height:
      260px;

  }


  .barcode-reader :deep(video) {

    min-height:
      260px;

  }


  .scanner-hint {

    font-size:
      11px;

    max-width:
      90%;

    overflow:
      hidden;

    text-overflow:
      ellipsis;

  }


  .unit-result {

    flex-direction:
      column;

  }


  .unit-photo-wrapper,
  .unit-photo {

    width:
      100%;

    min-width:
      0;

  }


  .unit-photo {

    height:
      220px;

  }


  .unit-info-row {

    flex-direction:
      column;

    gap:
      4px;

  }


  .unit-label {

    width:
      auto;

  }


  .result-grid {

    grid-template-columns:
      1fr;

  }


  .barcode-pencacahan-image {

    width:
      280px;

  }


  .photo-preview,
  .result-photo {

    width:
      100%;

    height:
      auto;

    max-height:
      350px;

  }


  .photo-upload-header {

    align-items:
      flex-start;

    flex-direction:
      column;

  }

}

</style>
<template>
  <NuxtLayout name="sideadmin">

    <!-- ===================================================== -->
    <!-- DELETE -->
    <!-- ===================================================== -->

    <Delete
      pesan="mau hapus unit ini ?"
      url="units"
      :id="this.id"
      :popup="this.popupDelete"
      @deleteInEmitter="deleteInEmitter"
      @toggleClose="switchClose"
    />


    <!-- ===================================================== -->
    <!-- HEADER -->
    <!-- ===================================================== -->

    <div class="row d-flex justify-content-between bd-highlight mb-3">

      <div class="text-white col-xl-8 mt-2">

        <div class="d-flex justify-content-between text-white">

          <!-- SEARCH -->

          <input
            v-model="search"
            class="form-control me-2"
            type="search"
            placeholder="Cari barcode"
            aria-label="Search"
            @keyup.enter="searchFunc"
          />

          <button
            @click="searchFunc"
            class="btn btn-outline-success"
            type="button"
          >
            Search
          </button>

        </div>

      </div>


      <!-- NEW UNIT -->
      <div class="col-sm-2 mt-2 text-white">
  <button
    type="button"
    class="btn btn-success btn-lg mb-2"
    @click="exportExcel"
  >
    📊 Export Excel
  </button>
  </div>
      <div class="col-sm-2 mt-2 text-white">

        <NuxtLink
          :to="`/admin/units/upload_unit`"
          class="btn btn-lg btn-primary text-white"
        >
          + New Unit
        </NuxtLink>

      </div>

    </div>



    <!-- ===================================================== -->
    <!-- TABLE -->
    <!-- ===================================================== -->

    <div class="container-fluid mt-4 text-dark table-container">

      <h3>
        Total Units: {{ total }}
      </h3>


      <div class="border rounded-3 overflow-auto">

        <table class="table table-striped mb-0">

          <thead>

            <tr>

              <!-- NO -->

              <th scope="col">
                No
              </th>

              <th scope="col">
                dibuat tanggal
              </th>

              <!-- FOTO -->

              <th
                scope="col"
                class="text-center"
              >
                Foto
              </th>


              <!-- BERAT -->

              <th scope="col">
                Berat
              </th>


              <!-- BARCODE -->

              <th scope="col">
                Barcode
              </th>


              <!-- AKSI -->

              <th scope="col">
                Aksi
              </th>

            </tr>

          </thead>


          <tbody>

            <!-- ================================================= -->
            <!-- DATA UNIT -->
            <!-- ================================================= -->

            <tr
              v-for="(unit, index) in units"
              :key="unit.id"
            >

              <!-- NO -->

              <th scope="row">

                {{
                  ((page - 1) * 10) + index + 1
                }}

              </th>

              
              <th scope="row">

                {{
                  unit.createdAt
                }}

              </th>

              <!-- ================================================= -->
              <!-- FOTO -->
              <!-- ================================================= -->

              <td class="text-center">

                <div
                  v-if="unit.foto"
                  class="photo-wrapper"
                  @click="openDetail(unit)"
                >

                  <img
                    :src="getFileUrl(unit.foto)"
                    alt="Foto Unit"
                    class="table-photo"
                  />

                </div>


                <div
                  v-else
                  class="no-photo"
                >

                  <span class="text-muted">
                    Tidak ada foto
                  </span>

                </div>

              </td>


              <!-- ================================================= -->
              <!-- BERAT -->
              <!-- ================================================= -->

              <td>

                {{ unit.berat ?? "-" }}

              </td>


              <!-- ================================================= -->
              <!-- BARCODE -->
              <!-- ================================================= -->

              <td>

                <NuxtLink
                  v-if="unit?.barcode"
                  :to="`/admin/units/detail_pencacahan_unit_${unit.barcode}`"
                >

                  {{ unit.barcode }}

                </NuxtLink>


                <span v-else>
                  -
                </span>

              </td>


              <!-- ================================================= -->
              <!-- AKSI -->
              <!-- ================================================= -->

              <td>

                <div
                  class="d-flex gap-2 align-items-center"
                >

                  <!-- DETAIL -->

                  <button
                    @click="openDetail(unit)"
                    type="button"
                    class="btn btn-sm btn-success text-white"
                  >
                    Detail
                  </button>


                  <!-- EDIT -->

                  <NuxtLink
                    :to="`/admin/projects/edit_unit_${unit.id}`"
                    class="btn btn-sm btn-primary text-white"
                  >
                    Edit
                  </NuxtLink>


                  <!-- DELETE -->

                  <button
                    @click="deleteFunc(unit.id)"
                    type="button"
                    class="btn btn-sm btn-danger text-white"
                  >
                    Hapus
                  </button>

                </div>

              </td>

            </tr>


            <!-- ================================================= -->
            <!-- EMPTY -->
            <!-- ================================================= -->

            <tr
              v-if="units.length === 0"
            >

              <td
                colspan="5"
                class="text-center py-4"
              >

                Tidak ada data unit.

              </td>

            </tr>

          </tbody>

        </table>

      </div>



      <!-- ===================================================== -->
      <!-- PAGINATION -->
      <!-- ===================================================== -->

      <div class="mt-3 mb-2">

        <nav
          aria-label="Pencacahan pagination"
        >

          <ul
            class="pagination justify-content-left"
            v-if="pagination"
          >

            <!-- PREVIOUS -->

            <li
              class="page-item"
              :class="{
                disabled: !pagination.prev
              }"
            >

              <button
                type="button"
                class="page-link"
                :disabled="!pagination.prev"
                @click="nextPage(pagination.prev)"
              >
                Previous
              </button>

            </li>


            <!-- NUMBER -->

            <li
              v-for="index in pagination.nums"
              :key="index"
              class="page-item"
              :class="{
                active:
                  Number(index) === Number(page)
              }"
            >

              <button
                type="button"
                class="page-link"
                @click="nextPage(index)"
              >

                {{ index }}

              </button>

            </li>


            <!-- NEXT -->

            <li
              class="page-item"
              :class="{
                disabled: !pagination.next
              }"
            >

              <button
                type="button"
                class="page-link"
                :disabled="!pagination.next"
                @click="nextPage(pagination.next)"
              >
                Next
              </button>

            </li>

          </ul>

        </nav>

      </div>

    </div>



    <!-- ===================================================== -->
    <!-- DETAIL MODAL -->
    <!-- ===================================================== -->

    <div
      class="modal fade"
      id="unitDetailModal"
      tabindex="-1"
      aria-labelledby="unitDetailModalLabel"
      aria-hidden="true"
    >

      <div
        class="modal-dialog modal-lg modal-dialog-centered"
      >

        <div class="modal-content">


          <!-- ================================================= -->
          <!-- MODAL HEADER -->
          <!-- ================================================= -->

          <div class="modal-header">

            <h5
              class="modal-title"
              id="unitDetailModalLabel"
            >
              Detail Unit
            </h5>


            <button
              type="button"
              class="btn-close"
              @click="closeDetail"
            ></button>

          </div>



          <!-- ================================================= -->
          <!-- MODAL BODY -->
          <!-- ================================================= -->

          <div class="modal-body">

            <div v-if="selectedUnit">

              <div class="row g-4">


                <!-- ================================================= -->
                <!-- FOTO -->
                <!-- ================================================= -->

                <div class="col-md-6">

                  <div class="card h-100">

                    <div class="card-header">
                      Foto Unit
                    </div>


                    <div
                      class="card-body text-center"
                    >

                      <img
                        v-if="selectedUnit.foto"
                        :src="getFileUrl(selectedUnit.foto)"
                        alt="Foto Unit"
                        class="img-fluid rounded"
                        style="
                          max-height: 300px;
                          width: 100%;
                          object-fit: contain;
                        "
                      />


                      <div
                        v-else
                        class="text-muted py-5"
                      >

                        <div class="mb-2">
                          Belum ada foto
                        </div>

                        <span class="small">
                          Silakan upload foto pada halaman edit unit.
                        </span>

                      </div>

                    </div>

                  </div>

                </div>



                <!-- ================================================= -->
                <!-- BARCODE -->
                <!-- ================================================= -->

                <div class="col-md-6">

                  <div class="card h-100">

                    <div class="card-header">
                      Barcode
                    </div>


                    <div
                      class="card-body text-center"
                    >

                      <img
                        v-if="selectedUnit.barcode_image"
                        :src="getFileUrl(selectedUnit.barcode_image)"
                        alt="Barcode"
                        class="img-fluid mb-3"
                        style="
                          max-height: 160px;
                          width: 100%;
                          object-fit: contain;
                        "
                      />


                      <div
                        v-else
                        class="text-muted py-5"
                      >
                        Barcode tidak tersedia
                      </div>


                      <!-- BARCODE TEXT -->

                      <div class="mb-3">

                        <div class="fw-bold">

                          <NuxtLink
                            v-if="selectedUnit?.barcode"
                            :to="`/admin/units/detail_pencacahan_unit_${selectedUnit.barcode}`"
                          >

                            {{ selectedUnit.barcode }}

                          </NuxtLink>


                          <span v-else>
                            -
                          </span>

                        </div>

                      </div>


                      <!-- INFO -->

                      <div
                        class="text-start border-top pt-3"
                      >

                        <!-- ID -->

                        <div class="mb-2">

                          <strong>
                            ID:
                          </strong>

                          <span class="text-break">
                            {{ selectedUnit.id }}
                          </span>

                        </div>


                        <!-- BERAT -->

                        <div class="mb-2">

                          <strong>
                            Berat:
                          </strong>

                          {{ selectedUnit.berat ?? '-' }}

                        </div>

                      </div>


                      <!-- PRINT -->

                      <button
                        type="button"
                        class="btn btn-primary mt-3"
                        @click="printBarcode(selectedUnit)"
                        :disabled="!selectedUnit.barcode_image"
                      >

                        Cetak Barcode

                      </button>

                    </div>

                  </div>

                </div>

              </div>

            </div>

          </div>



          <!-- ================================================= -->
          <!-- MODAL FOOTER -->
          <!-- ================================================= -->

          <div class="modal-footer">

            <button
              type="button"
              class="btn btn-secondary"
              @click="closeDetail"
            >
              Tutup
            </button>

          </div>

        </div>

      </div>

    </div>

  </NuxtLayout>
</template>



<script>

import { userStore } from "~/stores/user";
import { windowStore } from "~/stores/window";
import Delete from "../components/Delete.vue";


export default {

  data() {

    return {

      // =================================================
      // DATA
      // =================================================

      units: [],

      route: useRoute(),

      pagination: null,

      page: 1,

      total: 0,

      id: "",

      search: "",

      popupDelete: false,


      // Jangan gunakan nama "window"
      windowStoreInstance:
        windowStore(),


      // Unit yang sedang dibuka di modal
      selectedUnit: null,


      // Backend URL
      backendURL:
        useRuntimeConfig().public.backendURL,

    };

  },


  // =====================================================
  // COMPONENTS
  // =====================================================

  components: {

    Delete,

  },


  // =====================================================
  // MOUNTED
  // =====================================================

  async mounted() {

    await this.getData();

    this.windowStoreInstance.loading =
      false;

  },


  // =====================================================
  // METHODS
  // =====================================================

  methods: {
// =================================================
// EXPORT EXCEL
// =================================================

      async exportExcel() {

        try {

          const keyword =
            String(
              this.search || ""
            ).trim();


          const url =
            `${this.backendURL}/api/units/export/data`;


          const response =
            await fetch(
              `${url}?search=${encodeURIComponent(keyword)}`,
              {
                method: "GET",
              }
            );


          if (!response.ok) {

            throw new Error(
              `Export gagal: ${response.status}`
            );

          }


          const blob =
            await response.blob();


          const downloadUrl =
            globalThis.window.URL.createObjectURL(
              blob
            );


          const link =
            globalThis.document.createElement(
              "a"
            );


          link.href =
            downloadUrl;

          link.download =
            "data_unit.xlsx";


          globalThis.document.body.appendChild(
            link
          );


          link.click();


          link.remove();


          globalThis.window.URL.revokeObjectURL(
            downloadUrl
          );

        } catch (error) {

          console.error(
            "Gagal export Excel:",
            error
          );


          alert(
            "Gagal melakukan export Excel."
          );

        }

      },

    // =================================================
    // GET DATA
    // =================================================

    async getData(
      page = 1,
      search = this.search
    ) {

      try {

        const keyword =
          String(
            search || ""
          ).trim();


        this.page =
          Number(page);

        this.search =
          keyword;


        const response =
          await $fetch(
            `${this.backendURL}/api/units`,
            {

              method: "GET",

              query: {

                page:
                  this.page,

                limit:
                  10,

                search:
                  keyword,

              },

            }
          );


        // =================================================
        // DATA
        // =================================================

        this.units =
          response.data ?? [];


        // =================================================
        // PAGINATION
        // =================================================

        this.pagination =
          response.pagination ?? null;


        // =================================================
        // TOTAL
        // =================================================

        this.total =
          response.total ?? 0;

      } catch (error) {

        console.error(
          "Gagal mengambil data unit:",
          error
        );


        if (
          error?.status === 403
        ) {

          userStore().logout();

          await navigateTo(
            "/admin/login"
          );

        }

      }

    },


    // =================================================
    // SEARCH
    // =================================================

    async searchFunc() {

      const keyword =
        String(
          this.search || ""
        ).trim();


      // Reset halaman
      this.page = 1;


      // Update URL

      await navigateTo({

        path:
          "/admin/units/",

        query: {

          page: 1,

          search:
            keyword || undefined,

        },

      });


      // Ambil data

      await this.getData(
        1,
        keyword
      );

    },


    // =================================================
    // PAGINATION
    // =================================================

    async nextPage(num) {

      document.documentElement.scrollTop =
        0;

      document.body.scrollTop =
        0;


      await navigateTo({

        path:
          "/admin/units/",

        query: {

          page:
            num,

          search:
            this.search || undefined,

        },

      });


      await this.getData(
        num,
        this.search
      );

    },


    // =================================================
    // DETAIL
    // =================================================

    async openDetail(unit) {

      this.selectedUnit =
        unit;


      if (!process.client) {
        return;
      }


      const modalElement =
        document.getElementById(
          "unitDetailModal"
        );


      if (!modalElement) {
        return;
      }


      // Bootstrap 5

      const bootstrap =
        await import(
          "bootstrap"
        );


      const modal =
        bootstrap.Modal.getOrCreateInstance(
          modalElement
        );


      modal.show();

    },


    // =================================================
    // CLOSE DETAIL
    // =================================================

    async closeDetail() {

      if (!process.client) {
        return;
      }


      const modalElement =
        document.getElementById(
          "unitDetailModal"
        );


      if (modalElement) {

        const bootstrap =
          await import(
            "bootstrap"
          );


        const modal =
          bootstrap.Modal.getOrCreateInstance(
            modalElement
          );


        modal.hide();

      }


      this.selectedUnit =
        null;

    },


    // =================================================
    // FILE URL
    // =================================================

    getFileUrl(path) {

      if (!path) {

        return "";

      }


      // Kalau sudah URL lengkap

      if (
        path.startsWith(
          "http://"
        ) ||
        path.startsWith(
          "https://"
        )
      ) {

        return path;

      }


      // Kalau relative path

      return `${this.backendURL}${path}`;

    },


    // =================================================
    // PRINT BARCODE
    // =================================================

    printBarcode(unit) {

      if (
        !unit ||
        !unit.barcode_image
      ) {

        return;

      }


      const barcodeUrl =
        this.getFileUrl(
          unit.barcode_image
        );


      // PENTING:
      // gunakan globalThis.window
      // supaya tidak bentrok dengan Pinia store

      const printWindow =
        globalThis.window.open(
          "",
          "_blank",
          "width=600,height=500"
        );


      if (!printWindow) {

        alert(
          "Popup diblokir browser. Izinkan popup untuk website ini."
        );

        return;

      }


      printWindow.document.write(`

        <!DOCTYPE html>

        <html>

        <head>

          <title>
            Barcode ${unit.barcode || ""}
          </title>

          <style>

            @page {

              size: 50mm 30mm;

              margin: 0;

            }


            html,
            body {

              margin: 0;

              padding: 0;

              width: 50mm;

              height: 30mm;

            }


            .label {

              width: 50mm;

              height: 30mm;

              display: flex;

              flex-direction: column;

              align-items: center;

              justify-content: center;

              font-family: Arial, sans-serif;

              box-sizing: border-box;

            }


            .barcode {

              max-width: 45mm;

              max-height: 15mm;

              object-fit: contain;

            }


            .barcode-number {

              margin-top: 2mm;

              font-size: 9pt;

              font-weight: bold;

            }


            .info {

              margin-top: 1mm;

              font-size: 7pt;

            }

          </style>

        </head>


        <body>

          <div class="label">

            <img
              class="barcode"
              src="${barcodeUrl}"
              onload="window.print()"
            />


            <div class="barcode-number">

              ${unit.barcode || ""}

            </div>


            <div class="info">

              ID: ${unit.id || ""}

            </div>


            <div class="info">

              Berat: ${unit.berat ?? "-"}

            </div>

          </div>

        </body>

        </html>

      `);


      printWindow.document.close();

    },


    // =================================================
    // DELETE
    // =================================================

    deleteFunc(id) {

      this.popupDelete =
        true;

      this.id =
        id;

    },


    // =================================================
    // DELETE SUCCESS
    // =================================================

    async deleteInEmitter() {

      this.popupDelete =
        false;


      globalThis.window.scrollTo(
        0,
        0
      );


      await this.getData();

    },


    // =================================================
    // CLOSE DELETE
    // =================================================

    switchClose() {

      this.popupDelete =
        false;

      this.id =
        "";

    },

  },

};

</script>



<style scoped>

/* ================================================= */
/* TABLE */
/* ================================================= */

.table-container {
  width: 100%;
}


.table th,
.table td {
  vertical-align: middle;
}


/* ================================================= */
/* FOTO TABLE */
/* ================================================= */

.photo-wrapper {

  display: inline-flex;

  align-items: center;

  justify-content: center;

  cursor: pointer;

}


.table-photo {

  width: 70px;

  height: 70px;

  object-fit: cover;

  border-radius: 8px;

  border: 1px solid #dee2e6;

  transition:
    transform 0.2s ease,
    box-shadow 0.2s ease;

}


.table-photo:hover {

  transform: scale(1.08);

  box-shadow:
    0 4px 12px rgba(
      0,
      0,
      0,
      0.2
    );

}


.no-photo {

  min-width: 80px;

  font-size: 12px;

}


/* ================================================= */
/* PAGINATION */
/* ================================================= */

.pagination {

  margin-left: 25rem;

}


/* ================================================= */
/* MOBILE */
/* ================================================= */

@media (max-width: 580px) {

  table {

    width: 100% !important;

    min-width: 800px;

  }


  th {

    width: auto !important;

  }


  thead {

    width: 100% !important;

  }


  tbody {

    width: 100% !important;

  }


  .pagination {

    margin-left: 3rem;

  }

}

</style>
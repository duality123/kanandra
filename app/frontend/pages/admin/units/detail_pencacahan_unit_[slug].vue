<template>
  <NuxtLayout name="sideadmin">

    <!-- ===================================================== -->
    <!-- DELETE -->
    <!-- ===================================================== -->

    <Delete
      pesan="mau hapus pencacahan ini ?"
      url="pencacahan"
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

          <div class="input-group">

            <input
              v-model="search"
              class="form-control"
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


            <!-- CLEAR SEARCH -->

            <button
              v-if="search"
              @click="clearSearch"
              class="btn btn-outline-secondary"
              type="button"
            >
              Clear
            </button>

          </div>

        </div>

      </div>


      <!-- NEW -->

      <div class="col-sm-2 mt-2 text-white">

        <NuxtLink
          :to="`/admin/pencacahan/upload_pencacahan`"
          class="btn btn-lg btn-primary text-white"
        >
          + New Pencacahan
        </NuxtLink>

      </div>

    </div>


    <!-- ===================================================== -->
    <!-- TABLE -->
    <!-- ===================================================== -->

    <div class="container-fluid mt-4 text-dark table-container">

      <div
        class="d-flex justify-content-between align-items-center mb-3"
      >

        <!-- TOTAL -->

        <div class="d-flex align-items-center gap-4">

          <!-- TOTAL PENCACAHAN -->

          <h3 class="mb-0">
            Total Pencacahan: {{ total }}
          </h3>


          <!-- TOTAL BERAT -->

          <h3 class="mb-0">

            Total Berat:

            {{ formatBerat(totalBerat) }}

            kg dari

            {{ formatBerat(berat_unit) }}

            KG

          </h3>

        </div>


        <!-- SEARCH INFO -->

        <div
          v-if="search"
          class="text-muted"
        >

          Hasil pencarian:

          <strong>
            {{ search }}
          </strong>

        </div>

      </div>


      <!-- ===================================================== -->
      <!-- TABLE -->
      <!-- ===================================================== -->

      <div class="border rounded-3 overflow-auto">

        <table class="table table-striped table-hover mb-0">

          <thead>

            <tr>

              <!-- NO -->

              <th scope="col">
                No
              </th>


              <!-- TANGGAL -->

              <th scope="col">
                Tanggal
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


              <!-- UNIT BARCODE -->

              <th scope="col">
                Unit Barcode
              </th>


              <!-- AKSI -->

              <th scope="col">
                Aksi
              </th>

            </tr>

          </thead>


          <tbody>

            <!-- ================================================= -->
            <!-- DATA -->
            <!-- ================================================= -->

            <tr
              v-for="(item, index) in pencacahan"
              :key="item.id"
            >

              <!-- NO -->

              <th scope="row">

                {{
                  ((page - 1) * limit) + index + 1
                }}

              </th>


              <!-- TANGGAL -->

              <td>

                {{ formatDate(item.createdAt) }}

              </td>


              <!-- FOTO -->

              <td class="text-center">

                <div
                  v-if="item.foto"
                  class="photo-wrapper"
                  @click="openDetail(item)"
                >

                  <img
                    :src="getFileUrl(item.foto)"
                    alt="Foto Pencacahan"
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


              <!-- BERAT -->

              <td>

                {{ item.berat ?? "-" }}

              </td>


              <!-- BARCODE -->

              <td>

                <span class="fw-bold">

                  {{ item.barcode ?? "-" }}

                </span>

              </td>


              <!-- UNIT BARCODE -->

              <td>

                <span class="text-break">

                  {{ item.unit_barcode ?? "-" }}

                </span>

              </td>


              <!-- AKSI -->

              <td>

                <div
                  class="d-flex gap-2 align-items-center"
                >

                  <!-- DETAIL -->

                  <button
                    @click="openDetail(item)"
                    type="button"
                    class="btn btn-sm btn-success text-white"
                  >

                    Detail

                  </button>


                  <!-- EDIT -->

                  <NuxtLink
                    :to="`/admin/pencacahan/edit_pencacahan_${item.id}`"
                    class="btn btn-sm btn-primary text-white"
                  >

                    Edit

                  </NuxtLink>


                  <!-- DELETE -->

                  <button
                    @click="deleteFunc(item.id)"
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
              v-if="pencacahan.length === 0"
            >

              <td
                colspan="7"
                class="text-center py-4"
              >

                <div class="text-muted">

                  <div class="mb-2">

                    Tidak ada data pencacahan.

                  </div>


                  <div
                    v-if="search"
                    class="small"
                  >

                    Tidak ditemukan data untuk barcode:

                    <strong>

                      {{ search }}

                    </strong>

                  </div>

                </div>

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
            class="pagination justify-content-center"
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
      id="pencacahanDetailModal"
      tabindex="-1"
      aria-labelledby="pencacahanDetailModalLabel"
      aria-hidden="true"
    >

      <div
        class="modal-dialog modal-lg modal-dialog-centered"
      >

        <div class="modal-content">

          <!-- MODAL HEADER -->

          <div class="modal-header">

            <h5
              class="modal-title"
              id="pencacahanDetailModalLabel"
            >

              Detail Pencacahan

            </h5>


            <button
              type="button"
              class="btn-close"
              @click="closeDetail"
            ></button>

          </div>


          <!-- MODAL BODY -->

          <div class="modal-body">

            <div v-if="selectedItem">

              <div class="row g-4">

                <!-- ================================================= -->
                <!-- FOTO -->
                <!-- ================================================= -->

                <div class="col-md-6">

                  <div class="card h-100">

                    <div class="card-header">

                      Foto Pencacahan

                    </div>


                    <div
                      class="card-body text-center"
                    >

                      <img
                        v-if="selectedItem.foto"
                        :src="getFileUrl(selectedItem.foto)"
                        alt="Foto Pencacahan"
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

                          Silakan upload foto pada halaman edit pencacahan.

                        </span>

                      </div>

                    </div>

                  </div>

                </div>


                <!-- ================================================= -->
                <!-- QR CODE -->
                <!-- ================================================= -->

                <div class="col-md-6">

                  <div class="card h-100">

                    <div class="card-header">

                      QR Code

                    </div>


                    <div
                      class="card-body text-center"
                    >

                      <!-- QR IMAGE -->

                      <img
                        v-if="selectedItem.barcode_image"
                        :src="getFileUrl(selectedItem.barcode_image)"
                        alt="QR Code"
                        class="detail-qr-image"
                      />


                      <div
                        v-else
                        class="text-muted py-4"
                      >

                        QR Code image tidak tersedia

                      </div>


                      <!-- QR NUMBER -->

                      <div class="mb-3">

                        <div class="fw-bold">

                          {{ selectedItem.barcode || "-" }}

                        </div>

                      </div>


                      <!-- ================================================= -->
                      <!-- CETAK QR CODE -->
                      <!-- ================================================= -->

                      <button
                        v-if="selectedItem.barcode_image"
                        type="button"
                        class="btn btn-primary mb-3"
                        @click="printBarcode(selectedItem)"
                      >

                        🖨️ Cetak QR Code

                      </button>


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

                            {{ selectedItem.id }}

                          </span>

                        </div>


                        <!-- UNIT ID -->

                        <div class="mb-2">

                          <strong>
                            Unit Barcode:
                          </strong>

                          <span class="text-break">

                            {{ selectedItem.unit_barcode ?? "-" }}

                          </span>

                        </div>


                        <!-- BERAT -->

                        <div class="mb-2">

                          <strong>
                            Berat:
                          </strong>

                          {{ selectedItem.berat ?? "-" }}

                        </div>


                        <!-- CREATED -->

                        <div class="mb-2">

                          <strong>
                            Dibuat:
                          </strong>

                          {{ formatDate(selectedItem.createdAt) }}

                        </div>


                        <!-- UPDATED -->

                        <div class="mb-2">

                          <strong>
                            Diubah:
                          </strong>

                          {{ formatDate(selectedItem.updatedAt) }}

                        </div>

                      </div>

                    </div>

                  </div>

                </div>

              </div>


              <!-- ================================================= -->
              <!-- UNIT REFERENSI -->
              <!-- ================================================= -->

              <div
                v-if="selectedItem.unit"
                class="card mt-4"
              >

                <div class="card-header">

                  Unit Referensi

                </div>


                <div class="card-body">

                  <div class="row">

                    <div class="col-md-6">

                      <strong>

                        Unit ID:

                      </strong>


                      <div class="text-break">

                        {{ selectedItem.unit.id || "-" }}

                      </div>

                    </div>


                    <div class="col-md-6">

                      <strong>

                        Barcode Unit:

                      </strong>


                      <div>

                        {{ selectedItem.unit.barcode || "-" }}

                      </div>

                    </div>


                    <div class="col-md-6 mt-3">

                      <strong>

                        Berat Unit:

                      </strong>


                      <div>

                        {{ selectedItem.unit.berat ?? "-" }}

                      </div>

                    </div>

                  </div>

                </div>

              </div>

            </div>

          </div>


          <!-- ===================================================== -->
          <!-- MODAL FOOTER -->
          <!-- ===================================================== -->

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

      pencacahan: [],

      route: useRoute(),

      pagination: null,

      page: 1,

      limit: 10,

      total: 0,

      // Total berat dari BACKEND

      totalBerat: 0,

      id: "",

      berat_unit: 0,

      search: "",

      popupDelete: false,

      windowStoreInstance: windowStore(),

      // Item yang sedang dibuka di modal

      selectedItem: null,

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

    const page =
      Number(
        this.route.query.page || 1
      );


    const search =
      String(
        this.route.query.search || ""
      );


    this.page = page;

    this.search = search;


    await this.getData(
      page,
      search
    );


    this.windowStoreInstance.loading =
      false;

  },


  // =====================================================
  // METHODS
  // =====================================================

  methods: {


    // =================================================
    // GET DATA
    // =================================================

    async getData(
      page = 1,
      search = this.search
    ) {

      try {

        const keyword =
          String(search || "").trim();


        this.page =
          Number(page);


        this.search =
          keyword;


        const response =
          await $fetch(
            `${this.backendURL}/api/units/pencacahan/${this.route.params.slug}`,
            {

              method: "GET",

              query: {

                page:
                  this.page,

                limit:
                  this.limit,

                search:
                  keyword,

              },

            }
          );


        // =================================================
        // DATA TABLE
        // =================================================

        this.pencacahan =
          response.data ?? [];


        // =================================================
        // PAGINATION
        // =================================================

        this.pagination =
          response.pagination ?? null;


        // =================================================
        // TOTAL BERAT
        // =================================================

        this.totalBerat =
          Number(
            response.total_berat ?? 0
          );


        // =================================================
        // TOTAL DATA
        // =================================================

        this.total =
          response.total ?? 0;


        this.berat_unit =
          response.berat_unit ?? 0;


        console.log(
          "Total berat unit:",
          this.totalBerat
        );


      } catch (error) {

        console.error(
          "Gagal mengambil data pencacahan:",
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


      this.page =
        1;


      await navigateTo({

        path:
          `/admin/units/detail_pencacahan_unit_${this.route.params.slug}`,

        query: {

          page: 1,

          ...(keyword
            ? {
                search:
                  keyword,
              }
            : {}),

        },

      });


      await this.getData(
        1,
        keyword
      );

    },


    // =================================================
    // CLEAR SEARCH
    // =================================================

    async clearSearch() {

      this.search =
        "";


      this.page =
        1;


      await navigateTo({

        path:
          `/admin/units/detail_pencacahan_unit_${this.route.params.slug}`,

        query: {

          page: 1,

        },

      });


      await this.getData(
        1,
        ""
      );

    },


    // =================================================
    // PAGINATION
    // =================================================

    async nextPage(num) {

      if (!num) {

        return;

      }


      document.documentElement.scrollTop =
        0;


      document.body.scrollTop =
        0;


      await navigateTo({

        path:
          `/admin/units/detail_pencacahan_unit_${this.route.params.slug}`,

        query: {

          page:
            num,

          ...(this.search
            ? {
                search:
                  this.search,
              }
            : {}),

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

    async openDetail(item) {

      this.selectedItem =
        item;


      if (!process.client) {

        return;

      }


      const modalElement =
        document.getElementById(
          "pencacahanDetailModal"
        );


      if (!modalElement) {

        return;

      }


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
          "pencacahanDetailModal"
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


      this.selectedItem =
        null;

    },


    // =================================================
    // FILE URL
    // =================================================

    getFileUrl(path) {

      if (!path) {

        return "";

      }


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


      return `${this.backendURL}${path}`;

    },


    // =================================================
    // PRINT QR CODE THERMAL 58MM
    // =================================================

    printBarcode(item) {

      if (!item) {

        return;

      }


      if (!item.barcode_image) {

        alert(
          "QR Code image tidak tersedia."
        );

        return;

      }


      if (!process.client) {

        return;

      }


      const barcodeUrl =
        this.getFileUrl(
          item.barcode_image
        );


      const barcode =
        item.barcode || "-";


      const unitBarcode =
        item.unit_barcode || "-";


      const itemId =
        item.id || "-";


      const berat =
        item.berat ?? "-";


      /* ==========================================
         OPEN PRINT WINDOW
      ========================================== */

      const printWindow =
        globalThis.window.open(
          "",
          "_blank",
          "width=400,height=600"
        );


      if (!printWindow) {

        alert(
          "Popup diblokir browser. Izinkan popup untuk mencetak."
        );

        return;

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
            Cetak QR Code ${barcode}
          </title>


          <style>

            /* ======================================
               THERMAL 58MM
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

              background: white;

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
               QR CODE BESAR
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
               BARCODE / NOMOR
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
               INFO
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
                 NOMOR PENCACAHAN
            ================================== -->

            <div class="number">

              ${barcode}

            </div>


            <!-- ==================================
                 UNIT BARCODE
            ================================== -->

            <div class="info">

              Unit: ${unitBarcode}

            </div>


            <!-- ==================================
                 BERAT
            ================================== -->

            <div class="info">

              Berat: ${berat}

            </div>


          </div>

        </body>

        </html>

      `);


      printWindow.document.close();

    },


    // =================================================
    // FORMAT BERAT
    // =================================================

    formatBerat(value) {

      const number =
        Number(value) || 0;


      return number.toLocaleString(
        "id-ID",
        {

          minimumFractionDigits: 0,

          maximumFractionDigits: 2,

        }
      );

    },


    // =================================================
    // FORMAT DATE
    // =================================================

    formatDate(value) {

      if (!value) {

        return "-";

      }


      try {

        const date =
          new Date(value);


        if (
          Number.isNaN(
            date.getTime()
          )
        ) {

          return value;

        }


        return date.toLocaleString(
          "id-ID",
          {

            day: "2-digit",

            month: "2-digit",

            year: "numeric",

            hour: "2-digit",

            minute: "2-digit",

          }
        );

      } catch {

        return value;

      }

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


      await this.getData(
        this.page,
        this.search
      );


      if (
        this.pencacahan.length === 0 &&
        this.page > 1
      ) {

        this.page--;


        await this.nextPage(
          this.page
        );

      }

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

.pagination {

  margin-left: 0;

}


.table-container {

  width: 100%;

}


.table th,
.table td {

  vertical-align: middle;

}


.text-break {

  word-break: break-word;

}


/* ================================================= */
/* FOTO TABEL */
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

  transition: transform 0.2s ease;

}


.table-photo:hover {

  transform: scale(1.08);

}


.no-photo {

  min-width: 80px;

  font-size: 12px;

}


/* ================================================= */
/* QR CODE DETAIL */
/* ================================================= */

.detail-qr-image {

  width: 280px;

  height: 280px;

  max-width: 100%;

  object-fit: contain;

  image-rendering: pixelated;

  margin-bottom: 15px;

}


/* ================================================= */
/* TOTAL HEADER */
/* ================================================= */

.d-flex.align-items-center.gap-4 h3 {

  white-space: nowrap;

}


/* ================================================= */
/* RESPONSIVE */
/* ================================================= */

@media (max-width: 768px) {

  .table {

    min-width: 1100px;

  }


  .d-flex.align-items-center.gap-4 {

    gap: 1rem !important;

  }

}


@media (max-width: 580px) {

  .table-container {

    padding-left: 0;

    padding-right: 0;

  }


  .d-flex.align-items-center.gap-4 {

    flex-direction: column;

    align-items: flex-start !important;

    gap: 0.5rem !important;

  }


  .detail-qr-image {

    width: 240px;

    height: 240px;

  }

}

</style>
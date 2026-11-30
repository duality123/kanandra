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
            Total Berat: {{ totalBerat }} kg
          </h3>

        </div>


        <!-- SEARCH INFO -->

        <div
          v-if="search"
          class="text-muted"
        >
          Hasil pencarian:
          <strong>{{ search }}</strong>
        </div>

      </div>


      <div class="border rounded-3 overflow-auto">

        <table class="table table-striped table-hover mb-0">

          <thead>

            <tr>

              <th scope="col">
                No
              </th>

              <th scope="col">
                Tanggal
              </th>

              <th scope="col">
                Berat
              </th>

              <th scope="col">
                Barcode
              </th>

              <th scope="col">
                Unit Barcode
              </th>

              <th scope="col">
                Aksi
              </th>

            </tr>

          </thead>


          <tbody>

            <!-- DATA -->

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


              <!-- UNIT ID -->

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


            <!-- EMPTY -->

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



      <!-- ================================================= -->
      <!-- PAGINATION -->
      <!-- ================================================= -->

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
                active: Number(index) === Number(page)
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


                <!-- FOTO -->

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



                <!-- BARCODE -->

                <div class="col-md-6">

                  <div class="card h-100">

                    <div class="card-header">
                      Barcode
                    </div>


                    <div
                      class="card-body text-center"
                    >

                      <!-- Jika backend mempunyai barcode_image -->

                      <img
                        v-if="selectedItem.barcode_image"
                        :src="getFileUrl(selectedItem.barcode_image)"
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
                        class="text-muted py-4"
                      >
                        Barcode image tidak tersedia
                      </div>


                      <!-- BARCODE TEXT -->

                      <div class="mb-3">

                        <div class="fw-bold">
                          {{ selectedItem.barcode || "-" }}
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



              <!-- UNIT REFERENSI -->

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



          <!-- MODAL FOOTER -->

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

      id: "",

      search: "",

      popupDelete: false,

      // Jangan gunakan nama "window"
      windowStoreInstance: windowStore(),

      // Item yang sedang dibuka di modal
      selectedItem: null,

      // Backend URL
      backendURL:
        useRuntimeConfig().public.backendURL,

    };

  },


  // =====================================================
  // COMPUTED
  // =====================================================

  computed: {

    totalBerat() {

      const total =
        this.pencacahan.reduce(
          (sum, item) => {

            const berat =
              Number(item.berat) || 0;

            return sum + berat;

          },
          0
        );


      return total.toLocaleString(
        "id-ID",
        {
          minimumFractionDigits: 0,
          maximumFractionDigits: 2,
        }
      );

    },

  },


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
            `${this.backendURL}/api/pencacahan`,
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


        this.pencacahan =
          response.data ?? [];


        this.pagination =
          response.pagination ?? null;


        this.total =
          response.total ?? 0;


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


      // Reset halaman
      this.page = 1;


      // Update URL
      await navigateTo({

        path:
          "/admin/pencacahan/",

        query: {

          page: 1,

          ...(keyword
            ? {
                search: keyword,
              }
            : {}),

        },

      });


      // Ambil data langsung
      await this.getData(
        1,
        keyword
      );

    },


    // =================================================
    // CLEAR SEARCH
    // =================================================

    async clearSearch() {

      this.search = "";

      this.page = 1;


      await navigateTo({

        path:
          "/admin/pencacahan/",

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
          "/admin/pencacahan/",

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


      // Kalau page sekarang kosong
      // setelah delete, kembali ke page sebelumnya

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


/* =============================================== */
/* TOTAL HEADER */
/* =============================================== */

.d-flex.align-items-center.gap-4 h3 {
  white-space: nowrap;
}


/* =============================================== */
/* RESPONSIVE */
/* =============================================== */

@media (max-width: 768px) {

  .table {
    min-width: 1000px;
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

}

</style>
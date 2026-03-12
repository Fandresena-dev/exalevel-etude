<template>
    <div class="nk-app-root">
        <!-- main @s -->
        <div class="nk-main">
            <!-- sidebar @s -->
            <div
                class="nk-sidebar is-light nk-sidebar-fixed is-light"
                data-content="sidebarMenu"
            >
                <div class="nk-sidebar-element nk-sidebar-head">
                    <div class="nk-sidebar-brand">
                        <a
                            href="html/index.html"
                            class="logo-link nk-sidebar-logo"
                        >
                            <img
                                class="logo-light logo-img"
                                src="/images/logo.png"
                                srcset="/images/logo2x.png 2x"
                                alt="logo"
                            />
                            <img
                                class="logo-dark logo-img"
                                src="/images/logo-dark.png"
                                srcset="/images/logo-dark2x.png 2x"
                                alt="logo-dark"
                            />
                            <img
                                class="logo-small logo-img logo-img-small"
                                src="/images/logo-small.png"
                                srcset="/images/logo-small2x.png 2x"
                                alt="logo-small"
                            />
                        </a>
                    </div>
                    <div class="nk-menu-trigger me-n2">
                        <a
                            href="#"
                            class="nk-nav-toggle nk-quick-nav-icon d-xl-none"
                            data-target="sidebarMenu"
                            ><em class="icon ni ni-arrow-left"></em
                        ></a>
                    </div>
                </div>
                <MainMenu />
            </div>
            <!-- sidebar @e -->
            <!-- wrap @s -->
            <div class="nk-wrap">
                <!-- main header @s -->
                <div class="nk-header is-light nk-header-fixed is-light">
                    <div class="container-xl wide-xl">
                        <div class="nk-header-wrap">
                            <div class="nk-menu-trigger d-xl-none ms-n1 me-3">
                                <a
                                    href="#"
                                    class="nk-nav-toggle nk-quick-nav-icon"
                                    data-target="sidebarMenu"
                                    ><em class="icon ni ni-menu"></em
                                ></a>
                            </div>
                            <div class="nk-header-brand d-xl-none">
                                <a href="html/index.html" class="logo-link">
                                    <img
                                        class="logo-light logo-img"
                                        src="/images/logo.png"
                                        srcset="/images/logo2x.png 2x"
                                        alt="logo"
                                    />
                                    <img
                                        class="logo-dark logo-img"
                                        src="/images/logo-dark.png"
                                        srcset="/images/logo-dark2x.png 2x"
                                        alt="logo-dark"
                                    />
                                </a>
                            </div>
                            <div class="nk-header-menu is-light">
                                <div class="nk-header-menu-inner">
                                    <!-- Menu -->
                                    <ul class="nk-menu nk-menu-main">
                                        <li class="nk-menu-item has-sub">
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >Mastercard</span
                                                >
                                            </a>
                                        </li>
                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item has-sub">
                                            <router-link
                                                to="/billing-invoice"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >Billing Invoice</span
                                                >
                                            </router-link>
                                        </li>
                                        <!-- .nk-menu-item -->
                                    </ul>
                                    <!-- Menu -->
                                </div>
                            </div>
                            <!-- .nk-header-menu -->
                            <UserMenu />
                        </div>
                        <!-- .nk-header-wrap -->
                    </div>
                    <!-- .container-fliud -->
                </div>
                <!-- main header @e -->
                <!-- content @s -->
                <div class="nk-content nk-content-fluid">
                    <div class="container-xl wide-xl">
                        <div class="nk-content-body">
                            <div class="nk-block-head nk-block-head-sm">
                                <div class="nk-block-between">
                                    <div class="nk-block-head-content">
                                        <h3 class="nk-block-title page-title">
                                            Billing Invoice Mastercard
                                        </h3>
                                        <div class="nk-block-des text-soft">
                                            <p></p>
                                        </div>
                                    </div>
                                    <!-- .nk-block-head-content -->
                                    <div class="nk-block-head-content">
                                        <div
                                            class="toggle-wrap nk-block-tools-toggle"
                                        >
                                            <a
                                                href="#"
                                                class="btn btn-icon btn-trigger toggle-expand me-n1"
                                                data-target="pageMenu"
                                                ><em
                                                    class="icon ni ni-menu-alt-r"
                                                ></em
                                            ></a>
                                            <div
                                                class="toggle-expand-content"
                                                data-content="pageMenu"
                                            >
                                                <ul class="nk-block-tools g-3">
                                                    <li>
                                                        <a
                                                            href="#file-upload"
                                                            class="btn btn-primary"
                                                            data-bs-toggle="modal"
                                                            ><em
                                                                class="icon ni ni-upload-cloud"
                                                            ></em>
                                                            <span
                                                                >Upload</span
                                                            ></a
                                                        >
                                                    </li>
                                                    <li>
                                                        <div class="drodown">
                                                            <a
                                                                href="#"
                                                                class="dropdown-toggle btn btn-white btn-dim btn-outline-light"
                                                                data-bs-toggle="dropdown"
                                                                ><em
                                                                    class="d-none d-sm-inline icon ni ni-filter-alt"
                                                                ></em
                                                                ><span
                                                                    >Filtered
                                                                    By</span
                                                                ><em
                                                                    class="dd-indc icon ni ni-chevron-right"
                                                                ></em
                                                            ></a>
                                                            <div
                                                                class="dropdown-menu dropdown-menu-end"
                                                            >
                                                                <ul
                                                                    class="link-list-opt no-bdr"
                                                                    style="
                                                                        max-height: 300px;
                                                                        overflow-y: auto;
                                                                    "
                                                                >
                                                                    <li>
                                                                        <a
                                                                            href="#"
                                                                            @click.prevent="
                                                                                selectedCountry =
                                                                                    null
                                                                            "
                                                                        >
                                                                            <span
                                                                                >All
                                                                                Countries</span
                                                                            >
                                                                        </a>
                                                                    </li>
                                                                    <li
                                                                        v-for="country in existingCountries"
                                                                        :key="
                                                                            country.code
                                                                        "
                                                                    >
                                                                        <a
                                                                            href="#"
                                                                            @click.prevent="
                                                                                selectedCountry =
                                                                                    country.name
                                                                            "
                                                                        >
                                                                            <span
                                                                                >{{
                                                                                    country.name
                                                                                }}</span
                                                                            >
                                                                        </a>
                                                                    </li>
                                                                </ul>
                                                            </div>
                                                        </div>
                                                    </li>
                                                </ul>
                                            </div>
                                        </div>
                                        <!-- .toggle-wrap -->
                                    </div>
                                    <!-- .nk-block-head-content -->
                                </div>
                                <!-- .nk-block-between -->
                            </div>
                            <!-- .nk-block-head -->
                            <div class="nk-block">
                                <div
                                    class="row g-gs"
                                    style="max-height: 100vh; overflow-y: auto"
                                >
                                    <div
                                        class="col-sm-6 col-xl-4"
                                        v-for="country in existingCountries"
                                        :key="country.code"
                                    >
                                        <div class="card h-10">
                                            <div class="card-inner">
                                                <div class="project">
                                                    <div class="project-head">
                                                        <router-link
                                                            :to="`/billing-invoice/${country.code}`"
                                                            class="project-title"
                                                        >
                                                            <div
                                                                class="user-avatar sq bg-purple"
                                                            >
                                                                <span>{{
                                                                    country.code
                                                                }}</span>
                                                            </div>
                                                            <div
                                                                class="project-info"
                                                            >
                                                                <h6
                                                                    class="title"
                                                                >
                                                                    {{
                                                                        country.name
                                                                    }}
                                                                </h6>
                                                            </div>
                                                        </router-link>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            <!-- .nk-block -->
                        </div>
                    </div>
                </div>
                <!-- content @e -->
                <!-- footer @s -->
                <div class="nk-footer">
                    <div class="container-xl wide-xl">
                        <div class="nk-footer-wrap">
                            <div class="nk-footer-copyright">
                                &copy; 2026 CFS Africa
                            </div>
                        </div>
                    </div>
                </div>
                <!-- footer @e -->
            </div>
            <!-- wrap @e -->
        </div>
        <!-- main @e -->
    </div>
    <!-- app-root @e -->
    <!-- @@ File Upload Modal @e -->

    <div class="modal fade" tabindex="-1" role="dialog" id="file-upload">
        <div class="modal-dialog modal-md" role="document">
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-md">
                    <div class="nk-upload-form">
                        <h5 class="title mb-3">Upload File</h5>
                        <div
                            class="col-md-6"
                        >
                            <div class="form-group">
                                <ul class="btn-toolbar g-4 align-center">
                                    <li>
                                <label class="overline-title overline-title-alt">Country</label>
                                <div class="dropdown me-2 ms-2">
                                    <a
                                        href="#"
                                        class="btn btn-outline-light dropdown-toggle w-100 text-truncate"
                                        data-bs-toggle="dropdown"
                                        role="button"
                                        aria-haspopup="true"
                                        aria-expanded="false"
                                        >
                                        {{ selectedCountry?.name || '-- Select Country --' }}
                                    </a>
                                    <div
                                    class="dropdown-menu"
                                    style="max-height: 250px; overflow-y: auto; min-width: 100%;"
                                    >
                                    <a
                                        href="#"
                                        class="dropdown-item"
                                        @click.prevent="selectedCountry = null"
                                    >
                                        All Countries
                                    </a>

                                    <a
                                        v-for="country in countries"
                                        :key="country.code"
                                        href="#"
                                        class="dropdown-item"
                                        @click.prevent="selectedCountry = country"
                                    >
                                        {{ country.name }}
                                    </a>
                                    </div>
                                </div>
                                    </li>
                                    <li>
                                <label class="overline-title overline-title-alt">Company</label>
                                <div class="dropdown me-2 ms-2">
                                    <a
                                        href="#"
                                        class="btn btn-outline-light dropdown-toggle w-100 text-truncate"
                                        data-bs-toggle="dropdown"
                                        role="button"
                                        aria-haspopup="true"
                                        aria-expanded="false"
                                        >
                                        {{ selectedCompany?.name || '-- Select Company --' }}
                                    </a>
                                    <div
                                    class="dropdown-menu"
                                    style="max-height: 250px; overflow-y: auto; min-width: 100%;"
                                    >
                                    <a
                                        href="#"
                                        class="dropdown-item"
                                        @click.prevent="selectedCompany = null"
                                    >
                                        All Companies
                                    </a>

                                    <a
                                        v-for="company in companies"
                                        :key="company.id"
                                        href="#"
                                        class="dropdown-item"
                                        @click.prevent="selectedCompany = company"
                                    >
                                        {{ company.name }}
                                    </a>
                                    </div>
                                </div>
                                    </li>
                                </ul>
                            </div>
                        </div>
                        <br></br>
                        <div v-if="isUploading">
                            <div class="spinner-border spinner-border-sm text-primary" role="status">
                                <span class="visually-hidden">Loading...</span>
                            </div>
                            <span>
                                <em class="icon ni"></em>
                                <span class="text">Please wait while we process your files. Do not close or refresh.</span>
                            </span>
                        </div>
                        <div
                            ref="dropzoneRef"
                            class="upload-zone small bg-lighter"
                        >
                            <div class="dz-message" data-dz-message>
                                <span class="dz-message-text"
                                    ><span>Drag and drop</span> file here or
                                    <span>browse</span></span
                                >
                            </div>
                        </div>
                    </div>
                    <div class="nk-modal-action justify-end">
                        <ul class="btn-toolbar g-4 align-center">
                            <li>
                                <button type="button" class="btn btn-dim btn-primary" data-bs-dismiss="modal">
                                    Cancel
                                </button>
                            </li>
                            <li>
                                <button
                                    class="btn btn-primary"
                                    @click="handleValidateUpload"
                                    :data-bs-dismiss="isDone ? 'modal' : null"
                                >
                                    <div v-if="isExtracting">
                                        <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
                                        <span>Extraction in progress...</span>
                                    </div>
                                    <span v-if="!isExtracting && !isDone">Validate</span>
                                    <span v-if="isDone">Close</span>
                                </button>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick, computed } from "vue";
import { BucketService } from "../../shared/service/BucketService";
import { MetaDataService } from "../../shared/service/MetaDataService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";
import { BillingManualService } from "../../shared/service/BillingManualService";
import { ClientService } from "../../shared/service/ClientService";

const { getCountries, getExistingCountry } = MetaDataService();
const { getClients } = ClientService();

const countries = ref([]);
const companies = ref([]);
const selectedCountry = ref(null);
const existingCountries = ref([]);
const selectedCompany = ref(null);
const { createBucket } = BucketService();
const billingInvoiceS3Key = ref(null);
const billingInvoiceFilename = ref(null);
const isUploading = ref(false);
const isExtracting = ref(false);
const isDone = ref(false);

// Services
const {
   extractBillingInvoice,
   crossVerifyBillingInvoice
} = BillingManualService();

const loadCountries = async () => {
    try {
        countries.value = await getCountries();
    } catch (error) {
        console.error("Failed to load country", error);
    }
};

const loadExistingCountries = async () => {
    try {
        const result = await getExistingCountry();
        existingCountries.value = Object.entries(result).map(
            ([code, name]) => ({
                code,
                name,
            }),
        );
    } catch (error) {
        console.error("Failed to load country", error);
    }
};

const loadCompanies = async () => {
    try {
        companies.value = await getClients();
    } catch (error) {
        console.error("Failed to load companies", error);
    }
};

onMounted(async () => {
    loadCountries();
    loadExistingCountries();
    await loadCompanies();
    // S3 Operation
    await nextTick();

    // Wait a tick to make sure DOM is rendered
    NioApp?.Dropzone?.init?.();

    // Get Dropzone instance on the .upload-zone
    const dz = Dropzone.forElement(".upload-zone");
    if (dz) {
        dz.on("success", (file, response) => {
            isUploading.value = false;
            // Start treatment of billing manual
            billingInvoiceS3Key.value = response.s3_key;
            billingInvoiceFilename.value = response.filename;
        });
        dz.on("error", (file, error) => {
          isUploading.value = false;
            console.error("Upload failed", error);
            // Error occured when parsing the billing manual
        });
        dz.on("sending", function (file, xhr, formData) {
            isUploading.value = true;
            console.log("Sending file:", file);
            formData.append("path", `/CFS/BillingInvoice/${selectedCountry.value.code}/`);
            // Add Authorization header manually
            const token = localStorage.getItem("token");
            if (token) {
              xhr.setRequestHeader("Authorization", `Bearer ${token}`);
            }
        });
    } else {
        console.warn("Dropzone instance not found");
    }
});

const ingestBillingInvoice = async (keyS3,filename) => {
  try {
      const payload = {
        "keyS3": keyS3,
        "filename":filename,
        "company": selectedCompany.value.name,
        "country": selectedCountry.value.code
      }
      const result = await extractBillingInvoice(payload);
      await crossVerifyBillingInvoice();
  } catch (error) {
      console.error("Failed to parse billing invoice", error);
  }
};

const handleValidateUpload = async () => {
    try {
        isExtracting.value = true;
        if (!isDone.value) {
          await ingestBillingInvoice(billingInvoiceS3Key.value, billingInvoiceFilename.value);
          isDone.value = true;
          isExtracting.value = false;
        }
    } catch (err) {
        console.error("Failed to validate ", err);
    }
};
</script>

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

                                        <!-- .nk-menu-item -->
                                        <li
                                            class="nk-menu-item has-sub"
                                        >
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text">{{
                                                    countryCode
                                                }}</span>
                                            </a>
                                        </li>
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
                                            Billing Invoice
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
                                        </div>
                                        <!-- .toggle-wrap -->
                                    </div>
                                    <!-- .nk-block-head-content -->
                                </div>
                                <!-- .nk-block-between -->
                            </div>
                            <!-- .nk-block-head -->
                            <div class="nk-block">
                                <div class="row g-gs">
                                    <div
                                        class="col-sm-6 col-xl-4"
                                    >
                                        <div class="card h-10">
                                            <div class="card-inner">
                                                <div class="project">
                                                    <div class="project-head">
                                                        <router-link
                                                            :to="`/billing-invoice/${countryCode}/${clientName}/comparators`"
                                                            class="project-title"
                                                        >
                                                            <div
                                                                class="user-avatar sq bg-purple"
                                                            >
                                                                <span><em
                                                                        class="icon ni ni-menu-alt-r"
                                                                    ></em>
                                                                </span>
                                                            </div>
                                                            <div
                                                                class="project-info"
                                                            >
                                                                <h6
                                                                    class="title"
                                                                >
                                                                    View Comparators
                                                                </h6>
                                                            </div>
                                                        </router-link>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                    <div
                                        class="col-sm-6 col-xl-4"
                                    >
                                        <div class="card h-10">
                                            <div class="card-inner">
                                                <div class="project">
                                                    <div class="project-head">
                                                        <router-link
                                                            :to="`/billing-invoice/${countryCode}/${clientName}/uploads`"
                                                            class="project-title"
                                                        >
                                                            <div
                                                                class="user-avatar sq bg-purple"
                                                            >
                                                                <span><em
                                                                        class="icon ni ni-upload-cloud"
                                                                    ></em>
                                                                </span>
                                                            </div>
                                                            <div
                                                                class="project-info"
                                                            >
                                                                <h6
                                                                    class="title"
                                                                >
                                                                    Upload Invoices 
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
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import { MetaDataService } from "../../shared/service/MetaDataService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

const route = useRoute();
const countryCode = route.params.country_code as string;
const clientName = route.params.client as string;

</script>

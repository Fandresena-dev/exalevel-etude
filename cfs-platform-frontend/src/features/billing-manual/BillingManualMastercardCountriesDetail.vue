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
                                <template v-if="manuals">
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
                                                    to="/billing-manuals"
                                                    class="nk-menu-link nk-menu-toggle"
                                                >
                                                    <span class="nk-menu-text"
                                                        >Billing manual</span
                                                    >
                                                </router-link>
                                            </li>
                                            <!-- .nk-menu-item -->
                                            <li class="nk-menu-item has-sub">
                                                <a
                                                    href="#"
                                                    class="nk-menu-link nk-menu-toggle"
                                                >
                                                    <span class="nk-menu-text" 
                                                        >{{ countryCode }} </span
                                                    >
                                                </a>
                                            </li>
                                            <!-- .nk-menu-item -->
                                        </ul>
                                        <!-- Menu -->
                                    </div>
                                </template>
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
                                            Billing Manual
                                        </h3>
                                        <div
                                            class="nk-block-des text-soft"
                                            v-if="manualsCountByCountry"
                                        >
                                            <p>
                                                You have
                                                <span class="text-info">
                                                    {{
                                                        manualsCountByCountry.nb_pending
                                                    }}
                                                </span>
                                                incomplete and
                                                <span class="text-primary">{{
                                                    manualsCountByCountry.nb_completed
                                                }}</span>
                                                complete event id.
                                            </p>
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
                                                        <div class="dropdown">
                                                            <a
                                                            href="#"
                                                            class="btn btn-success"
                                                            data-bs-toggle="dropdown"
                                                            :class="{ 'disabled': exporting }"
                                                            >
                                                            <em class="icon ni ni-download"></em>
                                                            <span>Export to CSV</span>
                                                            <em class="dd-indc icon ni ni-chevron-right"></em>
                                                            </a>
                                                            <div class="dropdown-menu dropdown-menu-end">
                                                            <ul class="link-list-opt no-bdr">
                                                                <li><a href="#" @click.prevent="exportCsv('all')"><span>All</span></a></li>
                                                                <li><a href="#" @click.prevent="exportCsv('complete')"><span>Complete</span></a></li>
                                                                <li><a href="#" @click.prevent="exportCsv('incomplete')"><span>Incomplete</span></a></li>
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
                                <div class="card card-stretch">
                                    <div class="card-inner-group">
                                        <div
                                            class="card-inner position-relative card-tools-toggle"
                                        >
                                            <div class="card-title-group">
                                                <div class="card-tools">
                                                    <div
                                                        class="form-inline flex-nowrap gx-3"
                                                    >
                                                        <div class="card-title">
                                                            <h5 class="title">
                                                                All event Id
                                                            </h5>
                                                        </div>
                                                    </div>
                                                    <!-- .form-inline -->
                                                </div>
                                                <!-- .card-tools -->
                                                <div class="card-tools me-n1">
                                                    <ul
                                                        class="btn-toolbar gx-1"
                                                    >
                                                        <li
                                                            class="btn-toolbar-sep"
                                                        ></li>
                                                        <!-- li -->
                                                        <li>
                                                            <div
                                                                class="toggle-wrap"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="btn btn-icon btn-trigger toggle"
                                                                    data-target="cardTools"
                                                                    ><em
                                                                        class="icon ni ni-menu-right"
                                                                    ></em
                                                                ></a>
                                                                <div
                                                                    class="toggle-content"
                                                                    data-content="cardTools"
                                                                >
                                                                    <ul
                                                                        class="btn-toolbar gx-1"
                                                                    >
                                                                        <li
                                                                            class="toggle-close"
                                                                        >
                                                                            <a
                                                                                href="#"
                                                                                class="btn btn-icon btn-trigger toggle"
                                                                                data-target="cardTools"
                                                                                ><em
                                                                                    class="icon ni ni-arrow-left"
                                                                                ></em
                                                                            ></a>
                                                                        </li>
                                                                        <!-- li -->
                                                                        <li>
                                                                            <template
                                                                                v-if="
                                                                                    manuals
                                                                                "
                                                                            >
                                                                                <div
                                                                                    class="dropdown"
                                                                                >
                                                                                    <a
                                                                                        href="#"
                                                                                        class="btn btn-trigger btn-icon dropdown-toggle"
                                                                                        data-bs-toggle="dropdown"
                                                                                    >
                                                                                        <div
                                                                                            class="dot dot-primary"
                                                                                        ></div>
                                                                                        <em
                                                                                            class="icon ni ni-filter-alt"
                                                                                        ></em>
                                                                                    </a>
                                                                                    <div
                                                                                        class="filter-wg dropdown-menu dropdown-menu-xl dropdown-menu-end"
                                                                                    >
                                                                                        <div
                                                                                            class="dropdown-head"
                                                                                        >
                                                                                            <span
                                                                                                class="sub-title dropdown-title"
                                                                                                >Filter</span
                                                                                            >
                                                                                            <div
                                                                                                class="dropdown"
                                                                                            >
                                                                                                <a
                                                                                                    href="#"
                                                                                                    class="btn btn-sm btn-icon"
                                                                                                >
                                                                                                    <em
                                                                                                        class="icon ni ni-more-h"
                                                                                                    ></em>
                                                                                                </a>
                                                                                            </div>
                                                                                        </div>

                                                                                        <div
                                                                                            class="dropdown-body dropdown-body-rg"
                                                                                        >
                                                                                            <div
                                                                                                class="row gx-6 gy-3"
                                                                                            >
                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Event
                                                                                                            ID</label
                                                                                                        >
                                                                                                        <input
                                                                                                            v-model="
                                                                                                                filters.event_id
                                                                                                            "
                                                                                                            type="text"
                                                                                                            class="form-control"
                                                                                                        />
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Type</label
                                                                                                        >
                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.type
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.type"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Fee
                                                                                                            Type</label
                                                                                                        >
                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.fee_type
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.fee_type"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Billing
                                                                                                            Frequency</label
                                                                                                        >
                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.billing_frequency
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.billing_frequency"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Country</label
                                                                                                        >
                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.country
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="country in countries"
                                                                                                                :key="
                                                                                                                    country.code
                                                                                                                "
                                                                                                                :value="
                                                                                                                    country.code
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    country.name
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Product</label
                                                                                                        >

                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.product
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.product"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Category</label
                                                                                                        >

                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.category
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.category"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Product
                                                                                                            Type</label
                                                                                                        >

                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.product_type
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.product_type"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Region</label
                                                                                                        >

                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.region
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.region"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-6"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <label
                                                                                                            class="overline-title overline-title-alt"
                                                                                                            >Geography</label
                                                                                                        >

                                                                                                        <select
                                                                                                            v-model="
                                                                                                                filters.geography
                                                                                                            "
                                                                                                            class="form-select"
                                                                                                        >
                                                                                                            <option
                                                                                                                value=""
                                                                                                            ></option>
                                                                                                            <option
                                                                                                                v-for="(
                                                                                                                    label,
                                                                                                                    key
                                                                                                                ) in categories.geography"
                                                                                                                :key="
                                                                                                                    key
                                                                                                                "
                                                                                                                :value="
                                                                                                                    key
                                                                                                                "
                                                                                                            >
                                                                                                                {{
                                                                                                                    label
                                                                                                                }}
                                                                                                            </option>
                                                                                                        </select>
                                                                                                    </div>
                                                                                                </div>

                                                                                                <div
                                                                                                    class="col-12"
                                                                                                >
                                                                                                    <div
                                                                                                        class="form-group"
                                                                                                    >
                                                                                                        <button
                                                                                                            type="button"
                                                                                                            class="btn btn-secondary"
                                                                                                            @click="
                                                                                                                applyFilters
                                                                                                            "
                                                                                                        >
                                                                                                            Filter
                                                                                                        </button>
                                                                                                    </div>
                                                                                                </div>
                                                                                            </div>
                                                                                        </div>

                                                                                        <div
                                                                                            class="dropdown-foot between"
                                                                                        >
                                                                                            <a
                                                                                                class="clickable"
                                                                                                href="#"
                                                                                                @click.prevent="
                                                                                                    resetFilters
                                                                                                "
                                                                                                >Reset
                                                                                                Filter</a
                                                                                            >
                                                                                        </div>
                                                                                    </div>
                                                                                </div>
                                                                            </template>
                                                                            <!-- .dropdown -->
                                                                        </li>
                                                                        <!-- li -->
                                                                        <li>
                                                                            <div
                                                                                class="dropdown"
                                                                            >
                                                                                <a
                                                                                    href="#"
                                                                                    class="btn btn-trigger btn-icon dropdown-toggle"
                                                                                    data-bs-toggle="dropdown"
                                                                                >
                                                                                    <em
                                                                                        class="icon ni ni-setting"
                                                                                    ></em>
                                                                                </a>
                                                                                <div
                                                                                    class="dropdown-menu dropdown-menu-xs dropdown-menu-end"
                                                                                >
                                                                                    <ul class="link-check">
                                                                                        <li><span>Show</span></li>
                                                                                        <li :class="{ active: selectedStatus === 'all' }">
                                                                                            <a href="#" @click.prevent="selectedStatus = 'all'">All</a>
                                                                                        </li>
                                                                                        <li :class="{ active: selectedStatus === 'incomplete' }">
                                                                                            <a href="#" @click.prevent="selectedStatus = 'incomplete'">Incomplete</a>
                                                                                        </li>
                                                                                        <li :class="{ active: selectedStatus === 'completed' }">
                                                                                            <a href="#" @click.prevent="selectedStatus = 'completed'">Completed</a>
                                                                                        </li>
                                                                                    </ul>

                                                                                </div>
                                                                            </div>
                                                                            <!-- .dropdown -->
                                                                        </li>
                                                                        <!-- li -->
                                                                    </ul>
                                                                    <!-- .btn-toolbar -->
                                                                </div>
                                                                <!-- .toggle-content -->
                                                            </div>
                                                            <!-- .toggle-wrap -->
                                                        </li>
                                                        <!-- li -->
                                                    </ul>
                                                    <!-- .btn-toolbar -->
                                                </div>
                                                <!-- .card-tools -->
                                            </div>
                                            <!-- .card-title-group -->
                                            <div
                                                class="card-search search-wrap"
                                                data-search="search"
                                            >
                                                <div class="card-body">
                                                    <div class="search-content">
                                                        <a
                                                            href="#"
                                                            class="search-back btn btn-icon toggle-search"
                                                            data-target="search"
                                                            ><em
                                                                class="icon ni ni-arrow-left"
                                                            ></em
                                                        ></a>
                                                        <input
                                                            type="text"
                                                            class="form-control border-transparent form-focus-none"
                                                            placeholder="Search by user or email"
                                                        />
                                                        <button
                                                            class="search-submit btn btn-icon"
                                                        >
                                                            <em
                                                                class="icon ni ni-search"
                                                            ></em>
                                                        </button>
                                                    </div>
                                                </div>
                                            </div>
                                            <!-- .card-search -->
                                        </div>


                                        <!--  Overlay global de chargement -->
                                        <div
                                        v-if="loading"
                                        class="position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-center"
                                        style="background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(2px); z-index: 1055;"
                                        >
                                            <div class="d-flex align-items-center gap-3 p-4 rounded bg-white shadow-sm">
                                                <div
                                                class="spinner-border text-primary "
                                                role="status"
                                                style="width: 2rem; height: 2rem;"
                                                ></div>
                                                <div class="fw-medium text-muted fs-6 mb-0">Loading, please wait...</div>
                                            </div>
                                        </div>
                                        <!-- .card-inner -->
                                        <div class="card-inner p-0">
                                            <table class="table table-tranx">
                                                <thead>
                                                    <tr class="tb-tnx-head">
                                                        <th class="tb-tnx-id">
                                                            <span class=""
                                                                >#</span
                                                            >
                                                        </th>
                                                        <th class="tb-tnx-info">
                                                            <span
                                                                class="tb-tnx-desc d-none d-sm-inline-block"
                                                            >
                                                                <span
                                                                    >Event
                                                                    name</span
                                                                >
                                                            </span>
                                                            <span
                                                                class="tb-tnx-date d-md-inline-block d-none"
                                                            >
                                                                <span
                                                                    class="d-md-none"
                                                                    >Date</span
                                                                >
                                                                <span
                                                                    class="d-none d-md-block"
                                                                >
                                                                    <span
                                                                        >Type</span
                                                                    >
                                                                    <span
                                                                        >Fee
                                                                        Type</span
                                                                    >
                                                                </span>
                                                            </span>
                                                        </th>
                                                        <th
                                                            class="tb-tnx-amount is-alt"
                                                        >
                                                            <span
                                                                class="tb-tnx-total"
                                                                >Country</span
                                                            >
                                                            <span
                                                                class="tb-tnx-status d-none d-md-inline-block"
                                                                >Status</span
                                                            >
                                                        </th>
                                                        <th
                                                            class="tb-tnx-action"
                                                        >
                                                            <span>&nbsp;</span>
                                                        </th>
                                                    </tr>
                                                    <!-- tb-tnx-item -->
                                                </thead>
                                                <tbody>
                                                    <tr v-for="manual in manuals" :key="manual.id" class="tb-tnx-item">
                                                        <td class="tb-tnx-id">
                                                        <router-link :to="`/billing-manual/${countryCode}/${manual.id}`">
                                                            <span>{{ manual.event_id }}</span>
                                                        </router-link>
                                                        </td>

                                                        <td class="tb-tnx-info">
                                                        <div class="tb-tnx-desc">
                                                            <span class="title">
                                                            {{
                                                                manual.event_detail?.event_name
                                                                ? manual.event_detail.event_name.slice(0, 35) + "..."
                                                                : ""
                                                            }}
                                                            </span>
                                                        </div>
                                                        <div class="tb-tnx-date">
                                                            <span class="date">{{ manual.event_detail?.type }}</span>
                                                            <span class="date">{{ manual.event_detail?.fee_type }}</span>
                                                        </div>
                                                        </td>

                                                        <td class="tb-tnx-amount is-alt">
                                                        <div class="tb-tnx-total">
                                                            <span class="amount">{{ manual.country }}</span>
                                                        </div>

                                                        <!-- Badge basé sur selectedStatus -->
                                                        <div class="tb-tnx-status">
                                                            <span
                                                                v-if="manual.status"
                                                                class="badge badge-dot"
                                                                :class="manual.status === 'incomplete' ? 'bg-warning' : 'bg-success'"
                                                            >
                                                                {{ manual.status === 'incomplete' ? 'Incomplete' : 'Complete' }}
                                                            </span>

                                                            <!-- Fallback si (temporairement) l'API ne renvoie pas encore `status` -->
                                                            <span v-else class="badge badge-dot bg-secondary">—</span>
                                                        </div>
                                                        </td>

                                                        <td class="tb-tnx-action">
                                                        <div class="dropdown">
                                                            <a class="text-soft dropdown-toggle btn btn-icon btn-trigger" data-bs-toggle="dropdown">
                                                            <em class="icon ni ni-more-h"></em>
                                                            </a>
                                                            <div class="dropdown-menu dropdown-menu-end dropdown-menu-xs">
                                                            <ul class="link-list-plain">
                                                                <li>
                                                                <router-link :to="`/billing-manual/${manual.country}/${manual.event_id}`">
                                                                    <em class="icon ni ni-eye"></em>View
                                                                </router-link>
                                                                </li>
                                                                <li>
                                                                <a href="#"
                                                                    data-bs-toggle="modal"
                                                                    data-bs-target="#billing-manual-edit"
                                                                    @click="openEditModal(manual)">
                                                                    <em class="icon ni ni-edit"></em>Edit
                                                                </a>
                                                                </li>
                                                            </ul>
                                                            </div>
                                                        </div>
                                                        </td>
                                                    </tr>
                                                </tbody>
                                            </table>
                                        </div>
                                        <!-- .card-inner -->
                                    </div>
                                    <div class="card-inner">
                                    <div class="nk-block-between-md g-3">
                                        <div class="g">
                                        <ul class="pagination justify-content-center justify-content-md-start">
                                            <!-- Prev -->
                                            <li class="page-item" :class="{ disabled: currentPage === 1 }">
                                            <a
                                                class="page-link"
                                                href="#"
                                                @click.prevent="currentPage > 1 && (currentPage = currentPage - 1)"
                                            >Prev</a>
                                            </li>

                                            <!-- Pages + ellipses -->
                                            <li
                                            v-for="(page, idx) in visiblePages"
                                            :key="`vp-${idx}-${page}`"
                                            class="page-item"
                                            :class="{ active: currentPage === page, disabled: page === '...' }"
                                            >
                                            <a
                                                v-if="page !== '...'"
                                                class="page-link"
                                                href="#"
                                                @click.prevent="currentPage !== page && (currentPage = page)"
                                            >
                                                {{ page }}
                                            </a>
                                            <span v-else class="page-link">…</span>
                                            </li>

                                            <!-- Next -->
                                            <li class="page-item" :class="{ disabled: currentPage === totalPages || totalPages === 0 }">
                                            <a
                                                class="page-link"
                                                href="#"
                                                @click.prevent="currentPage < totalPages && (currentPage = currentPage + 1)"
                                            >Next</a>
                                            </li>
                                        </ul>
                                        </div>

                                        <div class="g">
                                            <div class="pagination-goto d-flex justify-content-center justify-content-md-start gx-3 align-items-center">
                                                <div>Page</div>
                                                <div>
                                                <div class="dropdown">
                                                    <a
                                                    href="#"
                                                    class="btn btn-outline-light dropdown-toggle"
                                                    data-bs-toggle="dropdown"
                                                    role="button"
                                                    aria-haspopup="true"
                                                    aria-expanded="false"
                                                    >
                                                    {{ currentPage }}
                                                    </a>
                                                    <div
                                                    class="dropdown-menu"
                                                    style="max-height: 200px; overflow-y: auto; min-width: 100px;"
                                                    >
                                                    <a
                                                        v-for="p in totalPages"
                                                        :key="`dd-${p}`"
                                                        href="#"
                                                        class="dropdown-item"
                                                        @click.prevent="currentPage = p"
                                                    >
                                                        {{ p }}
                                                    </a>
                                                    </div>
                                                </div>
                                                </div>
                                                <div>OF {{ totalPages }}</div>
                                            </div>
                                        </div><!-- .pagination-goto -->
                                    </div><!-- .nk-block-between -->
                                    </div><!-- .card-inner -->

                                    <!-- .card-inner-group -->
                                </div>
                                <!-- .card -->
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
    <!-- @@ Profile Edit Modal @e -->
    <div class="modal fade" role="dialog" id="billing-manual-edit">
        <div
            class="modal-dialog modal-dialog-centered modal-lg"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">Update Billing Manual</h5>
                    <ul class="nk-nav nav nav-tabs">
                        <li class="nav-item">
                            <a
                                class="nav-link active"
                                data-bs-toggle="tab"
                                href="#personal"
                                >Informations</a
                            >
                        </li>
                    </ul>
                    <!-- .nav-tabs -->
                    <div class="tab-content">
                        <div class="tab-pane active" id="personal">
                            <div class="row gy-4">
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="full-name"
                                            >Event Id</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="event_id"
                                            v-model="form.event_id"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="full-name"
                                            >Country</label
                                        >
                                        <select
                                            v-model="form.country"
                                            class="form-control form-control-lg form-select"
                                            id="country"
                                        >
                                            <option value="">
                                                -- Select Country --
                                            </option>
                                            <option
                                                v-for="country in countries"
                                                :key="country.code"
                                                :value="country.code"
                                            >
                                                {{ country.name }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Type</label
                                        >
                                        <select
                                            v-model="form.type"
                                            class="form-control form-control-lg form-select"
                                            id="type"
                                        >
                                            <option value="">
                                                -- Select Type --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.type"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Category</label
                                        >
                                        <select
                                            v-model="form.category"
                                            class="form-control form-control-lg form-select"
                                            id="category"
                                        >
                                            <option value="">
                                                -- Select Category --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.category"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Fee type</label
                                        >
                                        <select
                                            v-model="form.fee_type"
                                            class="form-control form-control-lg form-select"
                                            id="fee_type"
                                        >
                                            <option value="">
                                                -- Select Fee Type --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.fee_type"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Factor</label
                                        >
                                        <select
                                            v-model="form.factor"
                                            class="form-control form-control-lg form-select"
                                            id="factor"
                                        >
                                            <option value="">
                                                -- Select Factor --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.factor"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Billing Frequency</label
                                        >
                                        <select
                                            v-model="form.billing_frequency"
                                            class="form-control form-control-lg form-select"
                                            id="billing_frequency"
                                        >
                                            <option value="">
                                                -- Select Billing Frequency --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.billing_frequency"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Product</label
                                        >
                                        <select
                                            v-model="form.product"
                                            class="form-control form-control-lg form-select"
                                            id="product"
                                        >
                                            <option value="">
                                                -- Select Product --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.product"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Product sub-Type</label
                                        >
                                        <select
                                            v-model="form.product_sub_type"
                                            class="form-control form-control-lg form-select"
                                            id="product_sub_type"
                                        >
                                            <option value="">
                                                -- Select Product sub-Type --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.product_sub_type"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Product Type</label
                                        >
                                        <select
                                            v-model="form.product_type"
                                            class="form-control form-control-lg form-select"
                                            id="product_type"
                                        >
                                            <option value="">
                                                -- Select Product Type --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.product_type"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Region</label
                                        >
                                        <select
                                            v-model="form.region"
                                            class="form-control form-control-lg form-select"
                                            id="region"
                                        >
                                            <option value="">
                                                -- Select Region--
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.region"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Geography</label
                                        >
                                        <select
                                            v-model="form.geography"
                                            class="form-control form-control-lg form-select"
                                            id="geography"
                                        >
                                            <option value="">
                                                -- Select Product sub-Type --
                                            </option>
                                            <option
                                                v-for="(
                                                    label, key
                                                ) in categories.geography"
                                                :key="key"
                                                :value="key"
                                            >
                                                {{ label }}
                                            </option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-12">
                                    <ul
                                        class="align-center flex-wrap flex-sm-nowrap gx-4 gy-2"
                                    >
                                        <li>
                                            <a
                                                href="#"
                                                data-bs-dismiss="modal"
                                                class="btn btn-lg btn-primary"
                                                @click="saveManual"
                                                >Update</a
                                            >
                                        </li>
                                        <li>
                                            <a
                                                href="#"
                                                data-bs-dismiss="modal"
                                                class="link link-light"
                                                >Cancel</a
                                            >
                                        </li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                        <!-- .tab-pane -->
                    </div>
                    <!-- .tab-content -->
                </div>
                <!-- .modal-body -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modal-dialog -->
    </div>
    <!-- .modal -->
</template>

<script setup lang="ts">
import { ref, onMounted, reactive, nextTick, watchEffect, computed, watch } from "vue";
import { BillingManualService } from "../../shared/service/BillingManualService";
import { BucketService } from "../../shared/service/BucketService";
import type { ExportVariant } from "../../shared/service/BillingManualService";
import { MetaDataService } from "../../shared/service/MetaDataService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";
import { useRoute } from "vue-router";

const route = useRoute();
const countryCode = route.params.country_code as string;

const loading = ref(false);

// Services
const {
  getBillingManualByCountry,          // utilise maintenant (country_code, status, page, page_size)
  getBillingManualCount,
  getBillingManualCountByCountry,
  getBillingManualByFilter,           // on l’utilise pour appliquer les filtres côté backend
  updateBillingManual,
  downloadBillingCsv,
} = BillingManualService();

const { getCountries, getCategories } = MetaDataService();
const { createBucket } = BucketService();

// Données
const manuals = ref<any[]>([]);
const manualsCount = ref<any>({});
const manualsCountByCountry = ref<any>({});
const countries = ref<any[]>([]);
const categories = ref<any>({});
const dropzoneRef = ref<HTMLDivElement | null>(null);

// Filtres (UI → envoyés au backend)
const filters = ref({
  event_id: "",
  type: "",
  fee_type: "",
  factor: "",
  billing_frequency: "",
  country: "",
  product: "",
  category: "",
  product_type: "",
  region: "",
  geography: "",
});

// Formulaire d’édition
const form = reactive({
  id: null as number | null,
  event_id: "",
  type: "",
  fee_type: "",
  factor: "",
  billing_frequency: "",
  country: "",
  product: "",
  category: "",
  product_sub_type: "",
  product_type: "",
  region: "",
  geography: "",
});
const originalForm = ref<any>({});

// Upload
const uploadPayload = ref({
  path: "",
  object_name: "",
  type: "F",
  s3_key: "",
});

// Status + pagination (pilotés par le backend)
const selectedStatus = ref<"all" | "incomplete" | "completed">("all");
const currentPage = ref(1);
const pageSize = 10;
const totalItems = ref(0);
const totalPages = computed(() => Math.ceil(totalItems.value / pageSize));

// --------- CHARGEMENT LISTE (SOURCE DE VÉRITÉ) -----------
const fetchManuals = async () => {
  try {
    loading.value = true;
    // Appel minimal (country_code, status, page, page_size)
    const { items, total } = await getBillingManualByCountry(
      countryCode,
      selectedStatus.value,
      currentPage.value,
      pageSize,
      "Mastercard"
    );
    manuals.value = items;
    totalItems.value = total;
  } catch (error) {
    console.error("Failed to fetch manuals", error);
  } finally {
    loading.value = false;
  }
};

// --------- MÉTADONNÉES -----------
const loadBillingManualCount = async () => {
  try {
    manualsCount.value = await getBillingManualCount();
  } catch (error) {
    console.error("Failed to load manual count", error);
  }
};

const loadBillingManualCountByCountry = async () => {
  try {
    manualsCountByCountry.value = await getBillingManualCountByCountry(countryCode, "Mastercard");
  } catch (error) {
    console.error("Failed to load manual count by country", error);
  }
};

const loadCountries = async () => {
  try {
    countries.value = await getCountries();
  } catch (error) {
    console.error("Failed to load country", error);
  }
};

const loadCategories = async () => {
  try {
    categories.value = await getCategories();
  } catch (error) {
    console.error("Failed to load category", error);
  }
};

// --------- LIFECYCLE -----------
onMounted(async () => {
  loading.value = true;
  try {
    await loadBillingManualCount();
    await loadBillingManualCountByCountry();
    await loadCountries();
    await loadCategories();
    await fetchManuals(); // 🔹 liste depuis le backend (paginated)
  } catch (error) {
    console.error("Erreur lors du chargement initial", error);
  } finally {
    loading.value = false;
  }

  // S3 Operation
  await nextTick();

  // Init Dropzone si présent
  NioApp?.Dropzone?.init?.();
  const dz = Dropzone.forElement(".upload-zone");
  if (dz) {
    dz.on("success", (file, response) => {
      uploadPayload.value.object_name = response.filename;
      uploadPayload.value.path = "/";
      uploadPayload.value.s3_key = response.s3_key;
    });
    dz.on("error", (file, error) => {
      console.error("Upload failed", error);
    });
  } else {
    console.warn("Dropzone instance not found");
  }
});

watchEffect(() => {
  if (countryCode) {
    loadBillingManualCountByCountry();
  }
});

// Quand le status change → reset page + reload
watch(selectedStatus, () => {
  currentPage.value = 1;
  fetchManuals();
});

// Quand on change de page → reload
watch(currentPage, () => {
  fetchManuals();
});

// --------- ACTIONS UI -----------

// Appliquer filtres (envoie les filtres au backend + status/pagination)
const applyFilters = async () => {
  try {
    loading.value = true;
    currentPage.value = 1;
    const { items, total } = await getBillingManualByFilter({
      country_code: countryCode,
      status: selectedStatus.value,
      page: currentPage.value,
      page_size: pageSize,
      // mapping UI -> backend
      event_id: filters.value.event_id || undefined,
      product: filters.value.product || undefined,
      product_type: filters.value.product_type || undefined,
      type: filters.value.type || undefined,
      fee_type: filters.value.fee_type || undefined,
      factor: filters.value.factor || undefined,
      frequency: filters.value.billing_frequency || undefined, // backend: frequency
      region: filters.value.region || undefined,
      geography: filters.value.geography || undefined,
    });
    manuals.value = items;
    totalItems.value = total;
  } catch (err) {
    console.error("Failed to apply filters", err);
  } finally {
    loading.value = false;
  }
};

// Réinitialiser filtres
const resetFilters = async () => {
  filters.value = {
    event_id: "",
    type: "",
    fee_type: "",
    factor: "",
    billing_frequency: "",
    country: "",
    product: "",
    category: "",
    product_type: "",
    region: "",
    geography: "",
  };
  selectedStatus.value = "all";
  currentPage.value = 1;
  await fetchManuals();
};

// --------- ÉDITION -----------

const openEditModal = (manual: any) => {
  const matchedCountry = countries.value.find((c: any) => c.name === manual.event_detail?.country);

  Object.assign(form, {
    id: manual.id || null,
    event_id: manual.event_id || "",
    type: (manual.event_detail?.type || "").toLowerCase(),
    fee_type: (manual.event_detail?.fee_type || "").toLowerCase(),
    factor: (manual.event_detail?.factor || "").toLowerCase(),
    billing_frequency: (manual.event_detail?.billing_frequency || "").toLowerCase(),
    country: matchedCountry?.code || "",
    product: (manual.event_detail?.product || "").toLowerCase(),
    category: (manual.event_detail?.category || "").toLowerCase(),
    product_type: (manual.event_detail?.product_type || "").toLowerCase(),
    region: (manual.event_detail?.region || "").toLowerCase(),
    geography: (manual.event_detail?.geography || "").toLowerCase(),
  });

  originalForm.value = JSON.parse(JSON.stringify(form));
};

const buildUpdatePayload = (form: any, original: any, modifiedBy: string) => {
  const updates: Record<string, any> = {};
  const excludedKeys = ["id", "event_id"];

  for (const key in form) {
    if (Object.prototype.hasOwnProperty.call(form, key) && !excludedKeys.includes(key) && form[key] !== original[key]) {
      updates[key] = form[key];
    }
  }
  return { updates, modified_by: modifiedBy };
};

const saveManual = async () => {
  try {
    const payload = buildUpdatePayload(form, originalForm.value, "Elinah");
    if (Object.keys(payload.updates).length === 0) {
      alert("No update detected.");
      return;
    }
    await updateBillingManual(form.id, payload);
    await fetchManuals(); // 🔹 recharger la page courante avec les filtres/status
    alert("Modifications saved !");
  } catch (error) {
    console.error("Erreur lors de l'enregistrement :", error);
    alert("Erreur lors de l'enregistrement.");
  }
};

const resetForm = () => {
  Object.assign(form, JSON.parse(JSON.stringify(originalForm.value)));
};

// --------- EXPORT -----------

const exporting = ref(false);

const exportCsv = async (variant: ExportVariant) => {
  try {
    exporting.value = true;
    await downloadBillingCsv(variant, countryCode, "Mastercard");
  } finally {
    exporting.value = false;
  }
};

const handleExportClick = async (e: Event) => {
  e.preventDefault();
  await exportCsv("incomplete");
};

// --------- Pagination UI (affichage) -----------

const visiblePages = computed(() => {
  const total = totalPages.value;
  const current = currentPage.value;
  const pages: Array<number | string> = [];

  if (total <= 7) {
    for (let i = 1; i <= total; i++) pages.push(i);
  } else {
    if (current <= 3) {
      pages.push(1, 2, 3, "...", total - 1, total);
    } else if (current >= total - 2) {
      pages.push(1, 2, "...", total - 2, total - 1, total);
    } else {
      pages.push(1, "...", current - 1, current, current + 1, "...", total);
    }
  }
  return pages;
});
</script>

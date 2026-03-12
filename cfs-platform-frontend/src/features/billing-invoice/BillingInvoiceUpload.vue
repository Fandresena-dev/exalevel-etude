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
                                        <li class="nk-menu-item has-sub"
                                        >
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >{{ countryCode }}</span
                                                >
                                            </a>
                                        </li>
                                        <!-- .nk-menu-item -->
                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item">
                                            <a href="#" class="nk-menu-link">
                                                <span class="nk-menu-text"
                                                    >{{clientName}}</span
                                                >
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
                                            Upload invoices
                                        </h3>
                                        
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
                                                            <h6 class="title">
                                                                List of invoices uploaded
                                                            </h6>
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
                                                                        <!--li-->
                                                                        <li>
                                                                            <div class="dropdown">
                                                                                <a
                                                                                href="#"
                                                                                class="btn btn-trigger btn-icon dropdown-toggle"
                                                                                data-bs-toggle="dropdown"
                                                                                >
                                                                                <div :class="['dot', { 'dot-primary': hasActiveFilters }]"></div>
                                                                                <em class="icon ni ni-filter-alt"></em>
                                                                                </a>

                                                                                <div class="filter-wg dropdown-menu dropdown-menu-xl dropdown-menu-end">
                                                                                <div class="dropdown-head">
                                                                                    <span class="sub-title dropdown-title">Filter</span>
                                                                                    <div class="dropdown">
                                                                                    <a href="#" class="btn btn-sm btn-icon">
                                                                                        <em class="icon ni ni-more-h"></em>
                                                                                    </a>
                                                                                    </div>
                                                                                </div>

                                                                                <div class="dropdown-body dropdown-body-rg">
                                                                                    <div class="row gx-6 gy-3">

                                                                                    <!-- ICA Number -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">ICA Number</label>
                                                                                        <input
                                                                                            v-model="filters.ica"
                                                                                            type="text"
                                                                                            class="form-control"
                                                                                            placeholder="ex: 1234567890123"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Billing Cycle Date From -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Billing Date From</label>
                                                                                        <input
                                                                                            v-model="filters.billing_cycle_date_start"
                                                                                            type="date"
                                                                                            class="form-control"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Billing Cycle Date To -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Billing Date To</label>
                                                                                        <input
                                                                                            v-model="filters.billing_cycle_date_end"
                                                                                            type="date"
                                                                                            class="form-control"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Actions -->
                                                                                    <div class="col-12">
                                                                                        <div class="form-group">
                                                                                        <button
                                                                                            type="button"
                                                                                            class="btn btn-secondary me-2"
                                                                                            @click="applyFilters"
                                                                                        >
                                                                                            Filter
                                                                                        </button>
                                                                                        <button
                                                                                            type="button"
                                                                                            class="btn btn-light"
                                                                                            @click="resetFilters"
                                                                                        >
                                                                                            Reset
                                                                                        </button>
                                                                                        </div>
                                                                                    </div>
                                                                                    </div>
                                                                                </div>

                                                                                <div class="dropdown-foot between">
                                                                                    <span></span>
                                                                                </div>
                                                                                </div>
                                                                            </div>
                                                                        </li>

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
                                        </div>
                                        <!-- .card-inner -->
                                        <div class="card-inner p-0">
                                            <table class="table table-tranx">
                                                <thead>
                                                <tr class="tb-tnx-head">
                                                    <th class="tb-tnx-info">
                                                    <span>Name of the file</span>
                                                    </th>
                                                    <th class="tb-tnx-info">
                                                    <span class="tb-tnx-desc d-none d-sm-inline-block text-nowrap">
                                                        <span>ICA Number</span>
                                                    </span>
                                                    </th>
                                                    <th class="tb-tnx-amount is-alt">
                                                    <span class="tb-tnx-total">Number of lines</span>
                                                    </th>
                                                    <th class="tb-tnx-amount is-alt">
                                                    <span class="tb-tnx-total">Billing Cycle Date</span>
                                                    </th>
                                                    <!-- Colonne Actions pour aligner avec le <td class="tb-tnx-action"> -->
                                                    <th class="tb-tnx-action">
                                                    <span class="d-none d-sm-inline-block">Actions</span>
                                                    </th>
                                                </tr>
                                                </thead>

                                                <tbody>
                                                    <template v-if="invoiceSummaries.length">
                                                        <tr
                                                            v-for="summary in invoiceSummaries"
                                                            :key="summary.file_metadata_id || summary.filename"
                                                            class="tb-tnx-item"
                                                        >
                                                            <!-- Name of the file -->
                                                            <td class="tb-tnx-info">
                                                            <span class="title">{{ summary.filename || '—' }}</span>
                                                            </td>

                                                            <!-- ICA Number -->
                                                            <td class="tb-tnx-amount is-alt">
                                                            <span>{{ summary.ica_number || '—' }}</span>
                                                            </td>

                                                            <!-- Number of lines -->
                                                            <td class="tb-tnx-amount is-alt">
                                                            <div class="tb-tnx-status">
                                                                <span>{{ summary.number_of_lines ?? 0 }}</span>
                                                            </div>
                                                            </td>

                                                            <!-- Billing Cycle Date -->
                                                            <td class="tb-tnx-amount is-alt">
                                                            <div class="tb-tnx-date">
                                                                <span>
                                                                {{ new Date(summary.billing_cycle_date || summary.date_of_upload).toLocaleString() }}
                                                                </span>
                                                            </div>
                                                            </td>

                                                            <!-- Actions -->
                                                            <td class="tb-tnx-action">
                                                            <div class="dropdown">
                                                                <a class="text-soft dropdown-toggle btn btn-icon btn-trigger" data-bs-toggle="dropdown">
                                                                <em class="icon ni ni-more-h"></em>
                                                                </a>
                                                                <div class="dropdown-menu dropdown-menu-end dropdown-menu-xs">
                                                                    <ul class="link-list-plain">
                                                                        <li>
                                                                            <a href="#" @click.prevent="handleDelete(summary.file_metadata_id)">
                                                                            <em class="icon ni ni-delete"></em>Delete
                                                                            </a>
                                                                        </li>
                                                                    </ul>
                                                                </div>
                                                            </div>
                                                            </td>
                                                        </tr>
                                                    </template>
                                                </tbody>
                                            </table>
                                        </div>

                                        <!-- .card-inner -->
                                    </div>
                                    <!--
                                    <div class="card-inner">
                                        <div class="nk-block-between-md g-3">
                                            <div class="g">
                                                <ul class="pagination justify-content-center justify-content-md-start">
                                                    <li class="page-item" :class="{ disabled: currentPage === 1 }">
                                                        <a class="page-link" href="#" @click.prevent="currentPage--">Prev</a>
                                                    </li>

                                                    <li
                                                        v-for="page in visiblePages"
                                                        :key="page"
                                                        class="page-item"
                                                        :class="{
                                                        active: currentPage === page,
                                                        disabled: page === '...'
                                                        }"
                                                    >
                                                        <a
                                                        v-if="page !== '...'"
                                                        class="page-link"
                                                        href="#"
                                                        @click.prevent="currentPage = page"
                                                        >
                                                        {{ page }}
                                                        </a>
                                                        <span v-else class="page-link">…</span>
                                                    </li>

                                                    <li class="page-item" :class="{ disabled: currentPage === totalPages }">
                                                        <a class="page-link" href="#" @click.prevent="currentPage++">Next</a>
                                                    </li>
                                                </ul>
                                            </div>
                                            <div class="g">
                                                <div class="pagination-goto d-flex justify-content-center justify-content-md-start gx-3">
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
                                                                v-for="page in totalPages"
                                                                :key="page"
                                                                href="#"
                                                                class="dropdown-item"
                                                                @click.prevent="currentPage = page"
                                                                >
                                                                {{ page }}
                                                                </a>
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div>OF {{totalPages}}</div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                     .card-inner-group -->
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
    <div class="modal fade" role="dialog" id="invoice-summary">
        <div
            class="modal-dialog modal-dialog-centered modal-lg"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">Invoice Summary</h5>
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
                            <div class="card" v-if="invoiceSummary">
                                <ul
                                    class="data-list is-compact"
                                >
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                                Uploaded By
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{
                                                    invoiceSummary.company
                                                }}
                                            </div>
                                        </div>
                                    </li>
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                                Date of Invoice
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{
                                                    new Date(
                                                        invoiceSummary.date_of_upload,
                                                    ).toLocaleString()
                                                }}
                                            </div>
                                        </div>
                                    </li>
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                                ICA Number
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{ invoiceSummary.ica_number }}
                                            </div>
                                        </div>
                                    </li>
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                               Number of lines
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{ invoiceSummary.number_of_lines }}
                                            </div>
                                        </div>
                                    </li>
                                </ul>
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
import { ref, reactive, onMounted, computed, watch, nextTick } from "vue";
import { useRoute } from "vue-router";
import { BucketService } from "../../shared/service/BucketService";
import { InvoiceService } from "../../shared/service/InvoiceService";
import { MetaDataService } from "../../shared/service/MetaDataService";
import { ClientService } from "../../shared/service/ClientService";
import { BillingManualService } from "../../shared/service/BillingManualService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

const { getCountries, getExistingCountry } = MetaDataService();
const { getClients } = ClientService();

const route = useRoute();
const { getInvoiceSummary, deleteInvoiceSummary } = InvoiceService();
// Services
const {
   extractBillingInvoice,
   crossVerifyBillingInvoice
} = BillingManualService();

// --- Upload ---
const { createBucket } = BucketService();
const billingInvoiceS3Key = ref(null);
const billingInvoiceFilename = ref(null);
const isUploading = ref(false);
const isExtracting = ref(false);
const isDone = ref(false);

// --- Params fixes de la route ---
const countryCode = route.params.country_code as string | undefined;
const clientName = route.params.client as string | undefined;

// --- Sélections utilisateur (pour filtres) ---
const selectedCountry = ref<string | null>(countryCode ?? null);
const selectedCompany = ref<string | null>(clientName ?? null);

const countries = ref<{ code: string; name: string }[]>([]);
const companies = ref<string[]>([]);
const existingCountries = ref<{ code: string; name: string }[]>([]);
const invoiceSummaries = ref<any[]>([]);
const loadingSummary = ref(false);
const errorSummary = ref<string | null>(null);

// --- Filtres dynamiques ---
const filters = reactive({
  ica: "",
  billing_cycle_date_start: "",
  billing_cycle_date_end: "",
  country_code: selectedCountry.value, // init depuis route
  company: selectedCompany.value,      
});

// Point bleu si un filtre est actif
const hasActiveFilters = computed(() =>
  !!(
    filters.ica ||
    filters.billing_cycle_date_start ||
    filters.billing_cycle_date_end ||
    filters.country_code ||
    filters.company
  )
);

const buildParams = (): Record<string, any> => {
  const params: Record<string, any> = {};
  if (filters.ica) params.ica = String(filters.ica).trim();
  if (filters.billing_cycle_date_start) params.billing_cycle_date_start = filters.billing_cycle_date_start;
  if (filters.billing_cycle_date_end) params.billing_cycle_date_end = filters.billing_cycle_date_end;
  if (filters.country_code) params.country_code = filters.country_code;
  if (filters.company) params.company = filters.company; 
  return params;
};

const loadSummaries = async () => {
  loadingSummary.value = true;
  errorSummary.value = null;
  try {
    const data = await getInvoiceSummary(buildParams());
    invoiceSummaries.value = Array.isArray(data) ? data : [];
  } catch (err: any) {
    errorSummary.value =
      err?.response?.data?.detail ||
      err.message ||
      "Impossible de charger le résumé";
    invoiceSummaries.value = [];
  } finally {
    loadingSummary.value = false;
  }
};

const applyFilters = async () => {
  filters.country_code = selectedCountry.value;
  filters.company = selectedCompany.value; 
  await loadSummaries();
};

const resetFilters = async () => {
  filters.ica = "";
  filters.billing_cycle_date_start = "";
  filters.billing_cycle_date_end = "";
  filters.country_code = null;
  filters.company = null; 
  selectedCountry.value = null;
  selectedCompany.value = null;
  await loadSummaries();
};

const handleDelete = async (file_metadata_id: number) => {
  if (!confirm("Are you sure you want to delete this file and its invoice lines?")) return;
  try {
    await deleteInvoiceSummary(file_metadata_id);
    await loadSummaries();
  } catch (e: any) {
    alert(e?.response?.data?.detail || "Erreur lors de la suppression");
  }
};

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
    existingCountries.value = Object.entries(result).map(([code, name]) => ({ code, name }));
  } catch (error) {
    console.error("Failed to load existing countries", error);
  }
};

const loadCompanies = async () => {
  try {
    companies.value = await getClients();
  } catch (error) {
    console.error("Failed to load companies", error);
  }
};

// Si la route change, on synchronise countryCode/clientName et filtres
watch(
  () => route.params,
  (params) => {
    const newCountry = (params.country_code as string) ?? null;
    const newClient = (params.client as string) ?? null;
    selectedCountry.value = newCountry;
    selectedCompany.value = newClient;
    filters.country_code = newCountry;
    filters.company = newClient;
    loadSummaries();
  }
);

onMounted(async () => {
  await Promise.all([loadCountries(), loadExistingCountries(), loadCompanies()]);
  await loadSummaries();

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
          await ingestBillingInvoice(billingInvoiceS3Key.value,billingInvoiceFilename.value);
          isDone.value = true;
          isExtracting.value = false;
        }
    } catch (err) {
        console.error("Failed to validate ", err);
    }
};
</script>


<style scoped></style>

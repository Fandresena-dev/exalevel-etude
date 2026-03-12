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
                            href="html/dashboard.html"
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
                            <!-- .nk-header-brand -->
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
                                            Dashboard
                                        </h3>
                                        <div class="nk-block-des text-soft">
                                            <p>
                                                Welcome to Management Dashboard.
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
                                                    class="icon ni ni-more-v"
                                                ></em
                                            ></a>
                                            <div
                                                class="toggle-expand-content"
                                                data-content="pageMenu"
                                            >
                                                <ul class="nk-block-tools g-3">
                                                    <li
                                                        class="nk-block-tools-opt"
                                                    >
                                                        <!-- <a
                                                                href="#"
                                                                class="btn btn-primary"
                                                                ><em
                                                                    class="icon ni ni-reports"
                                                                ></em
                                                                ><span
                                                                    >Reports</span
                                                                ></a
                                                            >-->
                                                    </li>
                                                </ul>
                                            </div>
                                        </div>
                                    </div>
                                    <!-- .nk-block-head-content -->
                                </div>
                                <!-- .nk-block-between -->
                            </div>
                            <!-- .nk-block-head -->
                            <div class="nk-block-head nk-block-head-sm">
                                <div class="nk-block-between">
                                    <div class="nk-block-head-content">
                                        <h3 class="nk-block-title page-title">
                                            Dashboard
                                        </h3>
                                    </div>
                                    <div class="nk-fmg-actions">
                                        <ul class="nk-block-tools g-3">
                                            <li>
                                                <div class="drodown">
                                                    <a
                                                        href="#"
                                                        class="dropdown-toggle btn btn-white btn-dim btn-outline-light"
                                                        data-bs-toggle="dropdown"
                                                        ><em
                                                            class="d-none d-sm-inline icon ni ni-book"
                                                        ></em
                                                        ><span
                                                            ><span
                                                                class="d-none d-md-inline"
                                                                >Mastercard</span
                                                            ></span
                                                        ><em
                                                            class="dd-indc icon ni ni-chevron-right"
                                                        ></em
                                                    ></a>
                                                    <div
                                                        class="dropdown-menu dropdown-menu-end"
                                                    >
                                                        <ul
                                                            class="link-list-opt no-bdr"
                                                        >
                                                            <li>
                                                                <a href="#"
                                                                    ><span
                                                                        >All</span
                                                                    ></a
                                                                >
                                                            </li>
                                                            <li>
                                                                <a href="#"
                                                                    ><span
                                                                        >Mastercard</span
                                                                    ></a
                                                                >
                                                            </li>
                                                            <li>
                                                                <a href="#"
                                                                    ><span
                                                                        >Visa</span
                                                                    ></a
                                                                >
                                                            </li>
                                                            <li>
                                                                <a href="#"
                                                                    ><span
                                                                        >UPI</span
                                                                    ></a
                                                                >
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                            </li>
                                            <li>
                                                <div
                                                    class="btn btn-light"
                                                    data-bs-toggle="modal"
                                                    data-bs-target="#dashboard-criteria-modal"
                                                >
                                                    <em
                                                        class="icon ni ni-plus"
                                                    ></em
                                                    ><span>Add Item</span>
                                                </div>
                                            </li>
                                            <li>
                                                <button
                                                    class="btn btn-primary"
                                                    @click="resetLayout"
                                                >
                                                    <em
                                                        class="icon ni ni-reload-alt"
                                                    ></em>
                                                    <span>Reset Layout</span>
                                                </button>
                                            </li>
                                        </ul>
                                    </div>
                                </div>
                            </div>

                            <div class="nk-block">
                                <div class="row g-gs">
                                    <!-- KPI 1 -->
                                    <div
                                        v-if="dashboardVisibility.kpi1"
                                        class="col-lg-3 col-sm-6 dd-dropzone"
                                        id="col-kpi-1"
                                    >
                                        <div
                                            class="card h-100 bg-primary draggable"
                                            data-id="kpi-total"
                                        >
                                            <div class="nk-cmwg nk-cmwg1">
                                                <div class="card-inner pt-3">
                                                    <div
                                                        class="d-flex justify-content-between"
                                                    >
                                                        <div class="flex-item">
                                                            <div
                                                                class="text-white d-flex flex-wrap"
                                                            >
                                                                <span
                                                                    class="fs-2 me-1"
                                                                    >{{
                                                                        formattedTotalFees
                                                                    }}</span
                                                                >
                                                            </div>
                                                            <h6
                                                                class="text-white"
                                                            >
                                                                Total Fees
                                                            </h6>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div
                                                    class="nk-ck-wrap mt-auto overflow-hidden rounded-bottom"
                                                >
                                                    <div class="nk-cmwg1-ck">
                                                        <canvas
                                                            class="campaign-line-chart-s1 rounded-bottom"
                                                            id="runningCampaign"
                                                        ></canvas>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- KPI 2 -->
                                    <div
                                        v-if="dashboardVisibility.kpi2"
                                        class="col-lg-3 col-sm-6 dd-dropzone"
                                        id="col-kpi-2"
                                    >
                                        <div
                                            class="card h-100 bg-info draggable"
                                            data-id="kpi-fixed"
                                        >
                                            <div class="nk-cmwg nk-cmwg1">
                                                <div class="card-inner pt-3">
                                                    <div
                                                        class="d-flex justify-content-between"
                                                    >
                                                        <div class="flex-item">
                                                            <div
                                                                class="text-white d-flex flex-wrap"
                                                            >
                                                                <span
                                                                    class="fs-2 me-1"
                                                                    >{{
                                                                        formattedFixedFees
                                                                    }}</span
                                                                >
                                                            </div>
                                                            <h6
                                                                class="text-white"
                                                            >
                                                                Fixed Fees
                                                            </h6>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div
                                                    class="nk-cmwg1-ck mt-auto"
                                                >
                                                    <canvas
                                                        class="campaign-line-chart-s1 rounded-bottom"
                                                        id="totalAudience"
                                                    ></canvas>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- KPI 3 -->
                                    <div
                                        v-if="dashboardVisibility.kpi3"
                                        class="col-lg-3 col-sm-6 dd-dropzone"
                                        id="col-kpi-3"
                                    >
                                        <div
                                            class="card h-100 bg-warning draggable"
                                            data-id="kpi-variable"
                                        >
                                            <div class="nk-cmwg nk-cmwg1">
                                                <div class="card-inner pt-3">
                                                    <div
                                                        class="d-flex justify-content-between"
                                                    >
                                                        <div class="flex-item">
                                                            <div
                                                                class="text-white d-flex flex-wrap"
                                                            >
                                                                <span
                                                                    class="fs-2 me-1"
                                                                    >{{
                                                                        formattedVariableFees
                                                                    }}</span
                                                                >
                                                            </div>
                                                            <h6
                                                                class="text-white"
                                                            >
                                                                Variable Fees
                                                            </h6>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div
                                                    class="nk-ck-wrap mt-auto overflow-hidden rounded-bottom"
                                                >
                                                    <div class="nk-cmwg1-ck">
                                                        <canvas
                                                            class="campaign-bar-chart-s1 rounded-bottom"
                                                            id="avgRating"
                                                        ></canvas>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- KPI 4 -->
                                    <div
                                        v-if="dashboardVisibility.kpi4"
                                        class="col-lg-3 col-sm-6 dd-dropzone"
                                        id="col-kpi-4"
                                    >
                                        <div
                                            class="card h-100 bg-danger draggable"
                                            data-id="kpi-pending"
                                        >
                                            <div class="nk-cmwg nk-cmwg1">
                                                <div class="card-inner pt-3">
                                                    <div
                                                        class="d-flex justify-content-between"
                                                    >
                                                        <div class="flex-item">
                                                            <div
                                                                class="text-white d-flex flex-wrap"
                                                            >
                                                                <span
                                                                    class="fs-2 me-1"
                                                                    >{{
                                                                        formattedPendingReviews
                                                                    }}</span
                                                                >
                                                            </div>
                                                            <h6
                                                                class="text-white"
                                                            >
                                                                Pending Reviews
                                                            </h6>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div
                                                    class="nk-ck-wrap mt-auto overflow-hidden rounded-bottom"
                                                >
                                                    <div class="nk-cmwg1-ck">
                                                        <canvas
                                                            class="campaign-line-chart-s1 rounded-bottom"
                                                            id="newSubscriber"
                                                        ></canvas>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Chart 1 -->
                                    <div
                                        v-if="dashboardVisibility.kpi5"
                                        class="col-xxl-6 col-lg-6 dd-dropzone"
                                        id="col-main-1"
                                    >
                                        <div
                                            class="card card-full draggable"
                                            data-id="chart-top10"
                                        >
                                            <div class="card-inner">
                                                <div class="card-title-group">
                                                    <div class="card-title">
                                                        <h6 class="title">
                                                            Top 10 Billing
                                                            Events by Total
                                                            Charges
                                                        </h6>
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="card-inner pt-0">
                                                <div class="nk-cmwg2-ck mt-5">
                                                    <canvas
                                                        ref="barChartRef"
                                                        style="height: 400px"
                                                    ></canvas>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Chart 2 -->
                                    <div
                                        v-if="dashboardVisibility.kpi6"
                                        class="col-xxl-6 col-lg-6 dd-dropzone"
                                        id="col-main-2"
                                    >
                                        <div
                                            class="card card-full draggable"
                                            data-id="chart-trend"
                                        >
                                            <div class="card-inner">
                                                <div class="card-title-group">
                                                    <div class="card-title">
                                                        <h6 class="title">
                                                            Amount-based fees
                                                            trend over time
                                                        </h6>
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="card-inner pt-0">
                                                <div class="nk-cmwg2-ck">
                                                    <canvas
                                                        ref="chartRef"
                                                        style="height: 300px"
                                                    ></canvas>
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

    <!-- select modal -->
    <div class="modal fade" tabindex="-1" role="dialog" id="add-item-modal">
        <div class="modal-dialog modal-lg" role="document">
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-md">
                    <h5 class="title mb-4">Toggle Item</h5>
                    <div class="nk-country-region">
                        <ul class="toggle-grid">
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                        v-model="dashboardVisibility.kpi1"
                                    />
                                    <span class="custom-control-label"
                                        >Total Fees</span
                                    >
                                </label>
                            </li>
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                        v-model="dashboardVisibility.kpi2"
                                    />
                                    <span class="custom-control-label"
                                        >Fixed Fees</span
                                    >
                                </label>
                            </li>
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                        v-model="dashboardVisibility.kpi3"
                                    />
                                    <span class="custom-control-label"
                                        >Variable Fees</span
                                    >
                                </label>
                            </li>
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                        v-model="dashboardVisibility.kpi4"
                                    />
                                    <span class="custom-control-label"
                                        >Pending Reviews</span
                                    >
                                </label>
                            </li>
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                        v-model="dashboardVisibility.kpi5"
                                    />
                                    <span class="custom-control-label"
                                        >Top 10 Billing Events By Total
                                        Charges</span
                                    >
                                </label>
                            </li>
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                        v-model="dashboardVisibility.kpi6"
                                    />
                                    <span class="custom-control-label"
                                        >Amount-based fees trend over time</span
                                    >
                                </label>
                            </li>
                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Total Billed Amount (MTD/QTD/YTD)</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Charges by Billing Frequency (daily,
                                        weekly, monthly, quarterly)</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Bar chart: Total Fees by Fee Type
                                        (Flat, Variable, Tiered)</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >TreeMap: Fee Amount by Fee Type and
                                        Service Code</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Heatmap: Billing Frequency vs Fee Type
                                        matrix</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Table: Top 10-Tiered Fees by Volume
                                        Threshold</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Line chart: Amount-based fees trend
                                        over time</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Stacked Bar Chart: Spend by Region Type
                                        (Domestic / Intra-European /
                                        Inter-Regional)</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Map Chart: Volume and Fees by Issuer
                                        &amp; Merchant Country</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Sankey Chart: Flow from Issuer Region →
                                        Merchant Region → Billing Category</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Bar Chart: Top 10 Billing Events by
                                        Total Charges</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Table: Weekly Collection Amounts by
                                        ICA</span
                                    >
                                </label>
                            </li>

                            <li>
                                <label class="custom-control custom-switch">
                                    <input
                                        type="checkbox"
                                        class="custom-control-input"
                                    />
                                    <span class="custom-control-label"
                                        >Non–compliance fee per month</span
                                    >
                                </label>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
    <!-- .modal -->
    <!-- @@ Profile Edit Modal @e -->
    <div class="modal fade" role="dialog" id="dashboard-criteria-modal">
        <div
            class="modal-dialog modal-dialog-centered modal-lg"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">Dashboard Items</h5>
                    <ul class="nk-nav nav nav-tabs">
                        <li class="nav-item">
                            <a
                                class="nav-link active"
                                data-bs-toggle="tab"
                                href="#personal"
                                >Choose your options</a
                            >
                        </li>
                    </ul>
                    <!-- .nav-tabs -->
                    <div class="tab-content">
                        <div class="tab-pane active" id="personal">
                            <div class="row gy-4">
                                <!--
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
                                </div>-->
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Type</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.type"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Categories</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.category"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Fee Type</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.fee_type"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Factor</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.factor"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Billing Frequency</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.billing_frequency"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Product</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.product"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Product Sub-Type</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.product_sub_type"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Product Type</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.product_type"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Region</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.region"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle btn btn-light"
                                            data-bs-toggle="dropdown"
                                            >Geography</a
                                        >
                                        <div class="dropdown-menu">
                                            <ul class="link-tidy">
                                                <li
                                                    v-for="(
                                                        label, key
                                                    ) in categories.geography"
                                                >
                                                    <div
                                                        class="custom-control custom-control-sm custom-checkbox"
                                                    >
                                                        <input
                                                            type="checkbox"
                                                            class="custom-control-input"
                                                            checked=""
                                                            id="cdp1-blx"
                                                        />
                                                        <label
                                                            class="custom-control-label"
                                                            for="cdp1-blx"
                                                            >{{ label }}</label
                                                        >
                                                    </div>
                                                </li>
                                            </ul>
                                        </div>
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
                                                >Choose</a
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
</template>

<script setup lang="ts">
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";
import { ref, onMounted, computed, nextTick, reactive } from "vue";
import { DashboardService } from "../../shared/service/DashboardService";
import { Chart, registerables } from "chart.js";
import Sortable from "sortablejs";
import { MetaDataService } from "../../shared/service/MetaDataService";

Chart.register(...registerables);

const dashboardVisibility = ref({
    kpi1: true,
    kpi2: true,
    kpi3: true,
    kpi4: true,
    kpi5: true,
    kpi6: true,
});
//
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

const { getFeesSummary, getFeesTrend, getPendingReviewCount, getTop10Events } =
    DashboardService();

const { getCountries, getCategories } = MetaDataService();
const summaryData = ref([]);

const countries = ref<any[]>([]);
const categories = ref<any>({});
// KPI
const totalFees = ref(0);
const pendingReviews = ref(0);
const fixedFees = ref(0);
const variableFees = ref(0);
const loadFeesSummary = async () => {
    try {
        const data = await getFeesSummary();
        summaryData.value = data;
        totalFees.value = data.reduce((acc, item) => acc + item.total_fees, 0);
        fixedFees.value = data.reduce((acc, item) => acc + item.fixed, 0);
        variableFees.value = data.reduce((acc, item) => acc + item.variable, 0);
    } catch (error) {
        console.error("Erreur chargement frais", error);
    }
};
const formattedFixedFees = computed(() => formatAmount(fixedFees.value));
const formattedVariableFees = computed(() => formatAmount(variableFees.value));
// Formatage lisible
const formatAmount = (val: number): string => {
    if (val >= 1_000_000) return (val / 1_000_000).toFixed(1) + "M";
    if (val >= 1_000) return (val / 1_000).toFixed(1) + "K";
    return val.toFixed(2);
};

const formattedTotalFees = computed(() => formatAmount(totalFees.value));
const formattedPendingReviews = computed(() =>
    pendingReviews.value.toLocaleString(),
);

// Chart setup point 8 - linechart
const chartRef = ref<HTMLCanvasElement | null>(null);
let chartInstance: Chart | null = null;

const renderChart = () => {
    if (!chartRef.value || summaryData.value.length === 0) return;

    const labels = summaryData.value.map((item: any) => item.period);
    const values = summaryData.value.map((item: any) => item.total_fees);

    if (chartInstance) {
        chartInstance.destroy();
    }

    chartInstance = new Chart(chartRef.value, {
        type: "line",
        data: {
            labels,
            datasets: [
                {
                    label: "Total Billed Amount",
                    data: values,
                    borderColor: "#733AEA",
                    backgroundColor: "rgba(115, 58, 234, 0.1)",
                    tension: 0.4,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                },
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: "Month",
                    },
                },
                y: {
                    title: {
                        display: true,
                        text: "Fees (USD)",
                    },
                    beginAtZero: true,
                },
            },
        },
    });
};

const loadFeesTrend = async () => {
    try {
        const data = await getFeesTrend();
        summaryData.value = data;
        totalFees.value = data.reduce((acc, item) => acc + item.total_fees, 0);
        renderChart();
    } catch (error) {
        console.error("Erreur chargement des données du graphique", error);
    }
};

const loadPendingReviews = async () => {
    try {
        pendingReviews.value = await getPendingReviewCount();
    } catch (error) {
        console.error("Erreur chargement anomalies", error);
    }
};

//point 12
const topEvents = ref<any[]>([]);
const barChartRef = ref<HTMLCanvasElement | null>(null);
let barChartInstance: Chart | null = null;

const loadTop10Events = async () => {
    try {
        const data = await getTop10Events();
        topEvents.value = data;
        renderBarChart();
    } catch (error) {
        console.error("Erreur chargement top 10 events", error);
    }
};

const renderBarChart = () => {
    if (!barChartRef.value || topEvents.value.length === 0) return;

    const labels = topEvents.value.map((item) => item.event_id);
    const values = topEvents.value.map((item) => item.total_charge);

    if (barChartInstance) barChartInstance.destroy();

    barChartInstance = new Chart(barChartRef.value, {
        type: "bar",
        data: {
            labels,
            datasets: [
                {
                    label: "Total Charges (USD)",
                    data: values,
                    backgroundColor: "rgba(115, 58, 234, 0.3)", // 💜 DashLite-style
                    borderRadius: 6,
                    borderSkipped: false,
                    barThickness: 20,
                    maxBarThickness: 24,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            layout: {
                padding: 12,
            },
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: "#1A1C2D",
                    cornerRadius: 6,
                    padding: 10,
                    titleFont: { family: "Inter", size: 13, weight: "600" },
                    bodyFont: { family: "Inter", size: 12 },
                    callbacks: {
                        label: (context) => `$${context.raw.toLocaleString()}`,
                    },
                },
            },
            scales: {
                x: {
                    title: { display: true, text: "Billing Event" },
                    ticks: {
                        color: "#6b7a99",
                        font: { family: "Inter", size: 11 },
                        maxRotation: 45,
                        minRotation: 45,
                    },
                    grid: {
                        display: false,
                    },
                },
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: "Total Charges (USD)",
                    },
                    ticks: {
                        color: "#6b7a99",
                        font: { family: "Inter", size: 11 },
                        callback: (val) => `$${val}`,
                    },
                    grid: {
                        color: "#EFF1F7",
                        drawBorder: false,
                    },
                },
            },
        },
    });
};

// --- Drag & Drop ---
const STORAGE_KEY = "dashboard-layout-v1";

// ordre initial des cartes par colonne
const DEFAULT_LAYOUT: Layout = {
    "col-kpi-1": ["kpi-total"],
    "col-kpi-2": ["kpi-fixed"],
    "col-kpi-3": ["kpi-variable"],
    "col-kpi-4": ["kpi-pending"],
    "col-main-1": ["chart-top10"],
    "col-main-2": ["chart-trend"],
};

const COLUMN_IDS = [
    "col-kpi-1",
    "col-kpi-2",
    "col-kpi-3",
    "col-kpi-4",
    "col-main-1",
    "col-main-2",
];

// type pour représenter le layout
type Layout = Record<string, string[]>;

let sortables: Sortable[] = [];

/**
 * Lecture depuis localStorage
 */
function readLayout(): Layout | null {
    try {
        const raw = localStorage.getItem(STORAGE_KEY);
        return raw ? (JSON.parse(raw) as Layout) : null;
    } catch {
        return null;
    }
}

/**
 * Écriture dans localStorage
 */
function writeLayout(layout: Layout) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(layout));
}

/**
 * Capture l’état actuel du DOM
 */
function captureLayout(): Layout {
    const layout: Layout = {};
    for (const colId of COLUMN_IDS) {
        const el = document.getElementById(colId);
        const ids: string[] = [];
        if (el) {
            el.querySelectorAll<HTMLElement>("[data-id]").forEach((node) => {
                if (node.dataset.id) ids.push(node.dataset.id);
            });
        }
        layout[colId] = ids;
    }
    return layout;
}

/**
 * Reconstruit l’UI depuis un layout sauvegardé
 */
function applyLayout(layout: Layout) {
    for (const colId of COLUMN_IDS) {
        const el = document.getElementById(colId);
        if (!el) continue;
        layout[colId]?.forEach((cardId) => {
            const card = document.querySelector<HTMLElement>(
                `[data-id="${cardId}"]`,
            );
            if (card) el.appendChild(card);
        });
    }
}

/**
 * Init drag & drop
 */
function mountSortables() {
    // détruire avant de recréer
    sortables.forEach((s) => s.destroy());
    sortables = [];

    let dragSize = { w: 0, h: 0 };

    for (const colId of COLUMN_IDS) {
        const el = document.getElementById(colId);
        if (!el) continue;

        const sortable = Sortable.create(el, {
            group: "dashboard",
            animation: 150,
            handle: ".card", // ou ".card-inner" / ".card-title"
            ghostClass: "drag-ghost",
            chosenClass: "drag-chosen",
            dragClass: "drag-dragging",

            // garde la dimension visible pendant le drag
            forceFallback: true,
            fallbackOnBody: true,
            fallbackTolerance: 3,

            onChoose(evt) {
                const item = evt.item as HTMLElement;
                const rect = item.getBoundingClientRect();
                dragSize = { w: rect.width, h: rect.height };

                // fige la taille de la card d'origine
                item.style.width = `${rect.width}px`;
                item.style.height = `${rect.height}px`;
                item.style.boxSizing = "border-box";

                // communique la hauteur au placeholder .sortable-ghost (CSS var)
                document.documentElement.style.setProperty(
                    "--drag-h",
                    `${rect.height}px`,
                );
            },

            onClone(evt) {
                const clone = evt.clone as HTMLElement;
                clone.style.width = `${dragSize.w}px`;
                clone.style.height = `${dragSize.h}px`;
                clone.style.boxSizing = "border-box";
            },

            onEnd(evt) {
                // nettoie la taille forcée sur l’élément déplacé
                const item = evt.item as HTMLElement;
                item.style.width = "";
                item.style.height = "";
                item.style.boxSizing = "";

                // enlève la CSS var utilisée par .sortable-ghost
                document.documentElement.style.removeProperty("--drag-h");

                // sauvegarde le nouvel ordre
                writeLayout(captureLayout());
            },
        });

        sortables.push(sortable);
    }
}

function resetLayout() {
    // applique l’ordre par défaut
    applyLayout(DEFAULT_LAYOUT);
    // sauvegarde dans localStorage
    writeLayout(DEFAULT_LAYOUT);
    // re-monte les Sortables pour être sûr
    mountSortables();
}

// Active au montage
onMounted(async () => {
    loadFeesSummary();
    loadFeesTrend();
    loadPendingReviews();
    loadTop10Events();
    await loadCountries();
    await loadCategories();
    await nextTick();

    // Restaurer un layout si présent
    const saved = readLayout();
    if (saved) applyLayout(saved);

    mountSortables();
});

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
</script>

<style scoped>
.draggable {
    cursor: grab;
    margin-bottom: 1rem;
    width: 100%;
    box-sizing: border-box; /* garde la largeur de colonne */
}

.dd-dropzone {
    min-height: 8px; /* évite l’effondrement de la colonne */
}

/* élément qu’on déplace */
.drag-ghost {
    opacity: 0.5;
}
.drag-chosen {
    box-shadow: 0 0 0 2px rgba(44, 116, 255, 0.25) inset;
}
.drag-dragging {
    opacity: 0.9;
}

/* placeholder inséré dans la colonne pendant le drag */
.sortable-ghost {
    opacity: 0.3;
    background: #f4f6f9; /* optionnel pour voir le placeholder */
    border: 2px dashed #ccc; /* optionnel */
    height: var(--drag-h, auto);
    width: 100%;
    box-sizing: border-box;
    margin: 0 !important; /* empêche l’espace de s’allonger */
}

/* clone qui suit la souris (fallback) */
.sortable-fallback {
    box-sizing: border-box;
    box-shadow: 0 6px 24px rgba(0, 0, 0, 0.08); /* optionnel */
}

.toggle-grid {
    list-style: none;
    padding: 0;
    margin: 0;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 1rem 2rem; /* row gap, column gap */
}

.toggle-grid li {
    display: flex;
    align-items: center;
}

.custom-control.custom-switch {
    display: flex;
    align-items: center;
    gap: 0.75rem; /* space between toggle and text */
}

.custom-control-label {
    flex: 1; /* take remaining space */
    text-align: left; /* keep text aligned */
}
</style>

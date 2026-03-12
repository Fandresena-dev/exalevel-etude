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
                            href="html/copywriter/index.html"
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
                <!-- .nk-sidebar-element -->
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
                                <a
                                    href="html/copywriter/index.html"
                                    class="logo-link"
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
                                </a>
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
                                            Company Information
                                        </h3>
                                        <div class="nk-block-des">
                                            <p>
                                                Account information and license
                                                management.
                                            </p>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            <!-- .nk-block-head -->
                            <div class="nk-block">
                                <div class="card">
                                    <ul class="nav nav-tabs nav-tabs-s1 px-4">
                                        <li class="nav-item">
                                            <a
                                                class="nav-link active"
                                                data-bs-toggle="tab"
                                                href="#information-tab-pane"
                                                >Information</a
                                            >
                                        </li>
                                        <li class="nav-item">
                                            <a
                                                class="nav-link"
                                                data-bs-toggle="tab"
                                                href="#payment-billing-tab-pane"
                                                >Payment &amp; Billing</a
                                            >
                                        </li>
                                        <li class="nav-item">
                                            <a
                                                class="nav-link"
                                                data-bs-toggle="tab"
                                                href="#features-tab-pane"
                                                >Tokens</a
                                            >
                                        </li>
                                    </ul>
                                    <div class="card-inner">
                                        <div class="tab-content mt-0">
                                            <div
                                                class="tab-pane fade show active"
                                                id="information-tab-pane"
                                            >
                                                <div class="nk-data data-list">
                                                    <div class="data-head">
                                                        <h6
                                                            class="overline-title"
                                                        >
                                                            Basics
                                                        </h6>
                                                    </div>
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#profile-edit"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Company
                                                                Name</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >{{
                                                                    client?.name
                                                                }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                    <div class="data-item">
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Email</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >{{
                                                                    client?.email
                                                                }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more disable"
                                                                ><em
                                                                    class="icon ni ni-lock-alt"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#profile-edit"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Phone
                                                                Number</span
                                                            >
                                                            <span
                                                                class="data-value text-soft"
                                                                >{{
                                                                    client?.telephone
                                                                }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#profile-edit"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Country</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >{{
                                                                    client?.country_code
                                                                }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#profile-edit"
                                                        data-tab-target="#address"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Address</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >{{
                                                                    client?.address
                                                                }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                </div>
                                                <div class="nk-data data-list">
                                                    <div class="data-head">
                                                        <h6
                                                            class="overline-title"
                                                        >
                                                            License Details
                                                        </h6>
                                                    </div>
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#license-edit"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Validity</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >{{ license?.duration }} month(s)</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#license-edit"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Number of
                                                                users</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >{{ license?.max_users }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>
                                                    <!-- data-item -->
                                                    <!--
                                                    <div
                                                        class="data-item"
                                                        data-bs-toggle="modal"
                                                        data-bs-target="#license-edit"
                                                        data-tab-target="#address"
                                                    >
                                                        <div class="data-col">
                                                            <span
                                                                class="data-label"
                                                                >Token</span
                                                            >
                                                            <span
                                                                class="data-value"
                                                                >...</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="data-col data-col-end"
                                                        >
                                                            <span
                                                                class="data-more"
                                                                ><em
                                                                    class="icon ni ni-forward-ios"
                                                                ></em
                                                            ></span>
                                                        </div>
                                                    </div>-->
                                                    <!-- data-item -->
                                                </div>
                                                <!-- data-list -->
                                            </div>
                                            <!-- .tab-pane -->
                                            <div
                                                class="tab-pane fade"
                                                id="payment-billing-tab-pane"
                                            >
                                                <div
                                                    class="d-flex flex-wrap align-items-center justify-content-between mb-3"
                                                >
                                                    <h5 class="mb-0">
                                                        Subscription
                                                    </h5>
                                                    <ul class="d-flex gx-4">
                                                        <li>
                                                            <a
                                                                class="link link-danger fw-normal"
                                                                data-bs-toggle="modal"
                                                                href="#cancelSubscriptionModal"
                                                                >Cancel
                                                            </a>
                                                        </li>
                                                        <li>
                                                            <a
                                                                class="link link-primary fw-normal"
                                                                data-bs-toggle="modal"
                                                                href="#changePlanModal"
                                                                >Renew</a
                                                            >
                                                        </li>
                                                    </ul>
                                                </div>
                                                <!--
                                                <div
                                                    class="alert alert-warning alert-dismissible fade show mb-4 rounded-6"
                                                    role="alert"
                                                >
                                                    <p class="small mb-0">
                                                        Save big up to 75% on
                                                        your upgrade to our
                                                        <strong
                                                            ><a
                                                                class="alert-link"
                                                                href="#"
                                                                >Enterprise
                                                                plan</a
                                                            ></strong
                                                        >
                                                        and enjoy premium
                                                        features at a fraction
                                                        of the cost!
                                                    </p>
                                                    <div
                                                        class="d-inline-flex position-absolute end-0 top-50 translate-middle-y me-2"
                                                    >
                                                        <button
                                                            type="button"
                                                            class="btn btn-xs btn-icon btn-warning rounded-pill"
                                                            data-bs-dismiss="alert"
                                                        >
                                                            <em
                                                                class="icon ni ni-cross"
                                                            ></em>
                                                        </button>
                                                    </div>
                                                </div>
                                                -->
                                                <div class="row g-gs">
                                                    <div
                                                        class="col-xl-3 col-sm-6"
                                                    >
                                                        <div class="card">
                                                            <div
                                                                class="card-inner"
                                                            >
                                                                <div
                                                                    class="text-base mb-1"
                                                                >
                                                                    Next Due
                                                                    Date
                                                                </div>
                                                                <h5>
                                                                    Aug 18, 2025
                                                                </h5>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>Billing History</h5>
                                                </div>
                                                <div class="card">
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Subscription
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Payment
                                                                        Date
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-sm"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Total
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-sm"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Status
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col"
                                                                ></th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <!--
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        12
                                                                        Months
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-6 text-base d-inline-flex flex-wrap gap gx-2"
                                                                    >
                                                                        <span
                                                                            >Aug
                                                                            12,2025
                                                                        </span>
                                                                        <span
                                                                            >02:31
                                                                            PM</span
                                                                        >
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-sm"
                                                                >
                                                                    <div
                                                                        class="fs-6 text-base"
                                                                    >
                                                                        .
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-sm"
                                                                >
                                                                    <div
                                                                        class="badge bg-success-dim text-success rounded-pill"
                                                                    >
                                                                        Paid
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-end"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="link"
                                                                        >...</a
                                                                    >
                                                                </td>
                                                            </tr>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        12
                                                                        Months
                                                                        <div
                                                                            class="d-sm-none dot bg-warning"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-6 text-base d-inline-flex flex-wrap gap gx-2"
                                                                    >
                                                                        <span
                                                                            >Aug
                                                                            12,
                                                                            2025
                                                                        </span>
                                                                        <span
                                                                            >02:31
                                                                            PM</span
                                                                        >
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-sm"
                                                                >
                                                                    <div
                                                                        class="fs-6 text-base"
                                                                    >
                                                                        .
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-sm"
                                                                >
                                                                    <div
                                                                        class="badge bg-warning-dim text-warning rounded-pill"
                                                                    >
                                                                        Faild
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-end"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="link"
                                                                        >...</a
                                                                    >
                                                                </td>
                                                            </tr>
                                                            -->
                                                        </tbody>
                                                    </table>
                                                </div>
                                            </div>
                                            <div
                                                class="tab-pane fade"
                                                id="features-tab-pane"
                                            >
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>
                                                        Reconciliation &
                                                        Settlement
                                                    </h5>
                                                </div>
                                                <div class="card">
                                                    <!-- Table Reconciliation & Settlement -->
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    ></div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Mastercard
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Visa
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        UPI
                                                                    </div>
                                                                </th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Issuing
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                            v-model="form.license_type"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch2"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch2"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch3"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch3"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Acquiring
                                                                        <div
                                                                            class="d-sm-none dot bg-warning"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch4"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch4"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch5"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch5"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch6"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch6"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                        </tbody>
                                                    </table>
                                                    <!-- Table Reconciliation & Settlement -->
                                                </div>
                                                <!-- Governance start -->
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>Governance</h5>
                                                </div>
                                                <div class="card">
                                                    <!-- Table Reconciliation & Settlement -->
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    ></div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Mastercard
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Visa
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        UPI
                                                                    </div>
                                                                </th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Announcement
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch7"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch7"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch8"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch8"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch9"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch9"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Visa
                                                                        Business
                                                                        News
                                                                        <div
                                                                            class="d-sm-none dot bg-warning"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch10"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch10"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch11"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch11"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch12"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch12"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                        </tbody>
                                                    </table>
                                                    <!-- Table Reconciliation & Settlement -->
                                                </div>
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>P&L</h5>
                                                </div>
                                                <div class="card">
                                                    <!-- Table Reconciliation & Settlement -->
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    ></div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Mastercard
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Visa
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        UPI
                                                                    </div>
                                                                </th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Issuing
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch13"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch13"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch14"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch14"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch15"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch15"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Acquiring
                                                                        <div
                                                                            class="d-sm-none dot bg-warning"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch16"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch16"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch17"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch17"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch18"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch18"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                        </tbody>
                                                    </table>
                                                    <!-- Table Reconciliation & Settlement -->
                                                </div>
                                                <!-- Governance end -->
                                                <!-- Expense Management start -->
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>Expense Management</h5>
                                                </div>
                                                <div class="card">
                                                    <!-- Table Reconciliation & Settlement -->
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    ></div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Mastercard
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Visa
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        UPI
                                                                    </div>
                                                                </th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Mastercard
                                                                        Invoice
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch19"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch19"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch20"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch20"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch21"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch21"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Visa
                                                                        Billing
                                                                        Invoice
                                                                        <div
                                                                            class="d-sm-none dot bg-warning"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch22"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch22"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch23"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch23"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                        </tbody>
                                                    </table>
                                                    <!-- Table Reconciliation & Settlement -->
                                                </div>
                                                <!-- Dispute Management Start -->
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>Dispute Management</h5>
                                                </div>
                                                <div class="card">
                                                    <!-- Table Reconciliation & Settlement -->
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    ></div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Mastercard
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Visa
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        UPI
                                                                    </div>
                                                                </th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Chargeback
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                        </tbody>
                                                    </table>
                                                </div>
                                                <!-- Reporting Complicance Start -->
                                                <div
                                                    class="mt-4 pt-1 pb-1 mb-3"
                                                >
                                                    <h5>
                                                        Reporting Compliance
                                                    </h5>
                                                </div>
                                                <div class="card">
                                                    <table
                                                        class="table table-middle mb-0"
                                                    >
                                                        <thead
                                                            class="table-light"
                                                        >
                                                            <tr>
                                                                <th
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    ></div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Mastercard
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        Visa
                                                                    </div>
                                                                </th>
                                                                <th
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="fs-13px text-base"
                                                                    >
                                                                        UPI
                                                                    </div>
                                                                </th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <tr>
                                                                <td
                                                                    class="tb-col"
                                                                >
                                                                    <div
                                                                        class="caption-text"
                                                                    >
                                                                        Reporting
                                                                        <div
                                                                            class="d-sm-none dot bg-success"
                                                                        ></div>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                                <td
                                                                    class="tb-col tb-col-md"
                                                                >
                                                                    <div
                                                                        class="custom-control custom-switch"
                                                                    >
                                                                        <input
                                                                            type="checkbox"
                                                                            class="custom-control-input"
                                                                            id="customSwitch1"
                                                                        />
                                                                        <label
                                                                            class="custom-control-label"
                                                                            for="customSwitch1"
                                                                        ></label>
                                                                    </div>
                                                                </td>
                                                            </tr>
                                                        </tbody>
                                                    </table>
                                                    <!-- Table Reconciliation & Settlement -->
                                                </div>
                                            </div>
                                            <!-- .tab-pane -->
                                        </div>
                                        <!-- .tab-content -->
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
    <!-- .modal -->
    <!-- @@ Profile Edit Modal @e -->
    <div class="modal fade" role="dialog" id="profile-edit">
        <div
            class="modal-dialog modal-dialog-centered modal-lg"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">Update Profile</h5>
                    <ul class="nk-nav nav nav-tabs">
                        <li class="nav-item">
                            <a
                                class="nav-link active"
                                data-bs-toggle="tab"
                                href="#personal"
                                >Personal</a
                            >
                        </li>
                        <li class="nav-item">
                            <a
                                class="nav-link"
                                data-bs-toggle="tab"
                                href="#address"
                                >Address</a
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
                                            >Full Name</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="full-name"
                                            value=""
                                            placeholder="Enter Full name"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Display Name</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="display-name"
                                            value=""
                                            placeholder="Enter display name"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label class="form-label" for="phone-no"
                                            >Phone Number</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="phone-no"
                                            value="+880"
                                            placeholder="Phone Number"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="birth-day"
                                            >Date of Birth</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg date-picker"
                                            id="birth-day"
                                            placeholder="Enter your birth date"
                                        />
                                    </div>
                                </div>
                                <div class="col-12">
                                    <div class="custom-control custom-switch">
                                        <input
                                            type="checkbox"
                                            class="custom-control-input"
                                            id="latest-sale"
                                        />
                                        <label
                                            class="custom-control-label"
                                            for="latest-sale"
                                            >Use full name to display
                                        </label>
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
                                                >Update Profile</a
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
                        <div class="tab-pane" id="address">
                            <div class="row gy-4">
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-l1"
                                            >Address Line 1</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="address-l1"
                                            value="2337 Kildeer Drive"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-l2"
                                            >Address Line 2</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="address-l2"
                                            value=""
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-st"
                                            >State</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="address-st"
                                            value="Kentucky"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-county"
                                            >Country</label
                                        >
                                        <select
                                            class="form-select js-select2"
                                            id="address-county"
                                            data-ui="lg"
                                        >
                                            <option>Canada</option>
                                            <option>United State</option>
                                            <option>United Kindom</option>
                                            <option>Australia</option>
                                            <option>India</option>
                                            <option>Bangladesh</option>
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
                                                >Update Address</a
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
    <!-- @@ License Edit Modal @e -->
    <div class="modal fade" role="dialog" id="license-edit">
        <div
            class="modal-dialog modal-dialog-centered modal-lg"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">Update License</h5>
                    <ul class="nk-nav nav nav-tabs">
                        <li class="nav-item">
                            <a
                                class="nav-link active"
                                data-bs-toggle="tab"
                                href="#information"
                                >Information</a
                            >
                        </li>
                    </ul>
                    <!-- .nav-tabs -->
                    <div class="tab-content">
                        <div class="tab-pane active" id="personal">
                            <div class="row gy-4">
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label class="form-label" for="validity"
                                            >Validity</label
                                        >
                                        <select
                                            class="form-select"
                                            id="duration"
                                            data-ui="lg"
                                        >
                                            <option value="1">1 Month</option>
                                            <option value="3">3 Months</option>
                                            <option value="6">6 Months</option>
                                            <option value="12">1 Year</option>
                                            <option value="24">2 Years</option>
                                        </select>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="display-name"
                                            >Number of users</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="number-of-users"
                                            value="1"
                                            placeholder="Number of users"
                                        />
                                    </div>
                                </div>
                                <div class="col-12">
                                    <div class="form-group">
                                        <label class="form-label" for="token"
                                            >Token</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="token"
                                            value="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MSwiZmlyc3RuYW1lIjoiRHlsYW4iLCJsYXN0bmFtZSI6IkNoaW5uYXNhbXkiLCJ0eXBlIjoiU1VQRVJVU0VSIiwiZW1haWwiOiJkeWxhbi5jaGlubmFzYW15QGNmcy1hZnJpY2EuY29tIiwiY2xpZW50X2lkIjoxLCJleHAiOjE3NjAxODAxMjJ9.4rVUV_Hm6kLkiZmO_YtC8Kf56s57ZZaLhXKZd_0bXdM"
                                            placeholder="Token"
                                            readonly
                                        />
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
                                                >Update License</a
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
                        <div class="tab-pane" id="address">
                            <div class="row gy-4">
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-l1"
                                            >Address Line 1</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="address-l1"
                                            value="2337 Kildeer Drive"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-l2"
                                            >Address Line 2</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="address-l2"
                                            value=""
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-st"
                                            >State</label
                                        >
                                        <input
                                            type="text"
                                            class="form-control form-control-lg"
                                            id="address-st"
                                            value="Kentucky"
                                        />
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-county"
                                            >Country</label
                                        >
                                        <select
                                            class="form-select js-select2"
                                            id="address-county"
                                            data-ui="lg"
                                        >
                                            <option>Canada</option>
                                            <option>United State</option>
                                            <option>United Kindom</option>
                                            <option>Australia</option>
                                            <option>India</option>
                                            <option>Bangladesh</option>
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
                                                >Update Address</a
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
    <div class="modal fade" id="cancelSubscriptionModal" role="dialog">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-body p-4">
                    <div class="user-avatar md text-danger bg-danger-dim mb-3">
                        <em class="icon ni ni-spark-fill"></em>
                    </div>
                    <h4>Cancel Subscription</h4>
                    <p>
                        Are you sure you want to cancel subscription? License
                        for this company is valid till
                        <span class="text-dark">Aug 18, 2025</span>.
                    </p>
                    <!-- .card -->
                    <ul class="row gx-4 mt-4">
                        <li class="col-6">
                            <button
                                class="btn btn-outline-light btn-block"
                                data-bs-dismiss="modal"
                            >
                                Keep Plan
                            </button>
                        </li>
                        <li class="col-6">
                            <a
                                href="html/copywriter/pricing-plans.html"
                                class="btn btn-danger btn-block"
                                >I Understand, Cancel</a
                            >
                        </li>
                    </ul>
                </div>
                <!-- .modal-body -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modal-dialog -->
    </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";
import { ClientService } from "../../shared/service/ClientService";
import { LicenseService } from "../../shared/service/LicenseService";

const { getClientById } = ClientService();
const { getLicenseByClient } = LicenseService();
const client = ref(null);
const license = ref<any>(null);

/* Props definition */
const props = defineProps({
    id: {
        type: String,
        required: true,
    },
});

const form = ref({
    license_type : ""
});

/* Lifecycle Hooks */
onMounted(async () => {
    await loadClient(props.id);
});

/* Private Methods */
const loadClient = async (id: string) => {
    client.value = await getClientById(id);
    license.value = await getLicenseByClient(client.value.id);

    /*
    form.value = { ...client.value };
    const modalEl = document.getElementById("profile-edit");
    if (modalEl) {
        const modal = new bootstrap.Modal(modalEl);
        modal.show();
    }
    */
};

/* Event Handlers */
const handleSubmit = async () => {
    try {
        const response = await createClient(form.value);
        await loadClients();
    } catch (err) {
        console.error("Failed to submit form:", err);
    }
};
</script>

<style scoped>
.table thead th,
.table tbody td {
    width: 25%;
}
</style>

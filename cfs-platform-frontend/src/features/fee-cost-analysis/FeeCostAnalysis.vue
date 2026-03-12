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
                            <div class="nk-header-tools">
                                <ul class="nk-quick-nav">
                                    <li class="dropdown notification-dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle nk-quick-nav-icon"
                                            data-bs-toggle="dropdown"
                                        >
                                            <div
                                                class="icon-status icon-status-info"
                                            >
                                                <em
                                                    class="icon ni ni-bell"
                                                ></em>
                                            </div>
                                        </a>
                                        <div
                                            class="dropdown-menu dropdown-menu-xl dropdown-menu-end"
                                        >
                                            <div class="dropdown-head">
                                                <span
                                                    class="sub-title nk-dropdown-title"
                                                    >Notifications</span
                                                >
                                                <a href="#">Mark All as Read</a>
                                            </div>
                                            <div class="dropdown-body">
                                                <div class="nk-notification">
                                                    <div
                                                        class="nk-notification-item dropdown-inner"
                                                    >
                                                        <div
                                                            class="nk-notification-icon"
                                                        >
                                                            <em
                                                                class="icon icon-circle bg-primary-dim ni ni-share"
                                                            ></em>
                                                        </div>
                                                        <div
                                                            class="nk-notification-content"
                                                        >
                                                            <div
                                                                class="nk-notification-text"
                                                            >
                                                                Iliash shared
                                                                <span
                                                                    >Dashlite-v2</span
                                                                >
                                                                with you.
                                                            </div>
                                                            <div
                                                                class="nk-notification-time"
                                                            >
                                                                Just now
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-notification-item dropdown-inner"
                                                    >
                                                        <div
                                                            class="nk-notification-icon"
                                                        >
                                                            <em
                                                                class="icon icon-circle bg-info-dim ni ni-edit"
                                                            ></em>
                                                        </div>
                                                        <div
                                                            class="nk-notification-content"
                                                        >
                                                            <div
                                                                class="nk-notification-text"
                                                            >
                                                                Iliash
                                                                <span
                                                                    >invited</span
                                                                >
                                                                you to edit
                                                                <span
                                                                    >DashLite</span
                                                                >
                                                                folder
                                                            </div>
                                                            <div
                                                                class="nk-notification-time"
                                                            >
                                                                2 hrs ago
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-notification-item dropdown-inner"
                                                    >
                                                        <div
                                                            class="nk-notification-icon"
                                                        >
                                                            <em
                                                                class="icon icon-circle bg-primary-dim ni ni-share"
                                                            ></em>
                                                        </div>
                                                        <div
                                                            class="nk-notification-content"
                                                        >
                                                            <div
                                                                class="nk-notification-text"
                                                            >
                                                                You have shared
                                                                <span
                                                                    >project
                                                                    v2</span
                                                                >
                                                                with Parvez.
                                                            </div>
                                                            <div
                                                                class="nk-notification-time"
                                                            >
                                                                7 days ago
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-notification-item dropdown-inner"
                                                    >
                                                        <div
                                                            class="nk-notification-icon"
                                                        >
                                                            <em
                                                                class="icon icon-circle bg-success-dim ni ni-spark"
                                                            ></em>
                                                        </div>
                                                        <div
                                                            class="nk-notification-content"
                                                        >
                                                            <div
                                                                class="nk-notification-text"
                                                            >
                                                                Your
                                                                <span
                                                                    >Subscription</span
                                                                >
                                                                renew
                                                                successfully.
                                                            </div>
                                                            <div
                                                                class="nk-notification-time"
                                                            >
                                                                2 month ago
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                                <!-- .nk-notification -->
                                            </div>
                                            <!-- .nk-dropdown-body -->
                                            <div class="dropdown-foot center">
                                                <a href="#">View All</a>
                                            </div>
                                        </div>
                                    </li>
                                    <li
                                        class="dropdown language-dropdown d-none d-sm-block me-n1"
                                    >
                                        <a
                                            href="#"
                                            class="dropdown-toggle nk-quick-nav-icon"
                                            data-bs-toggle="dropdown"
                                        >
                                            <div
                                                class="quick-icon border border-light"
                                            >
                                                <img
                                                    class="icon"
                                                    src="/images/flags/uk.png"
                                                    alt=""
                                                />
                                            </div>
                                        </a>
                                        <div
                                            class="dropdown-menu dropdown-menu-end"
                                        >
                                            <ul class="language-list">
                                                <li>
                                                    <a
                                                        href="#"
                                                        class="language-item"
                                                    >
                                                        <img
                                                            src="/images/flags/uk.png"
                                                            alt=""
                                                            class="language-flag"
                                                        />
                                                        <span
                                                            class="language-name"
                                                            >English</span
                                                        >
                                                    </a>
                                                </li>
                                                <li>
                                                    <a
                                                        href="#"
                                                        class="language-item"
                                                    >
                                                        <img
                                                            src="/images/flags/french.png"
                                                            alt=""
                                                            class="language-flag"
                                                        />
                                                        <span
                                                            class="language-name"
                                                            >Français</span
                                                        >
                                                    </a>
                                                </li>
                                            </ul>
                                        </div>
                                    </li>
                                    <!-- .dropdown -->
                                    <li class="dropdown user-dropdown">
                                        <a
                                            href="#"
                                            class="dropdown-toggle"
                                            data-bs-toggle="dropdown"
                                        >
                                            <div class="user-toggle">
                                                <div class="user-avatar sm">
                                                    <em
                                                        class="icon ni ni-user-alt"
                                                    ></em>
                                                </div>
                                            </div>
                                        </a>
                                        <div
                                            class="dropdown-menu dropdown-menu-md dropdown-menu-end"
                                        >
                                            <div
                                                class="dropdown-inner user-card-wrap bg-lighter d-none d-md-block"
                                            >
                                                <div class="user-card">
                                                    <div class="user-avatar">
                                                        <span>AB</span>
                                                    </div>
                                                    <div class="user-info">
                                                        <span class="lead-text"
                                                            >Abu Bin
                                                            Ishtiyak</span
                                                        >
                                                        <span class="sub-text"
                                                            >info@softnio.com</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="dropdown-inner">
                                                <ul class="link-list">
                                                    <li>
                                                        <a
                                                            href="html/user-profile-regular.html"
                                                            ><em
                                                                class="icon ni ni-user-alt"
                                                            ></em
                                                            ><span
                                                                >View
                                                                Profile</span
                                                            ></a
                                                        >
                                                    </li>
                                                    <li>
                                                        <a
                                                            href="html/user-profile-setting.html"
                                                            ><em
                                                                class="icon ni ni-setting-alt"
                                                            ></em
                                                            ><span
                                                                >Account
                                                                Setting</span
                                                            ></a
                                                        >
                                                    </li>
                                                    <li>
                                                        <a
                                                            href="html/user-profile-activity.html"
                                                            ><em
                                                                class="icon ni ni-activity-alt"
                                                            ></em
                                                            ><span
                                                                >Login
                                                                Activity</span
                                                            ></a
                                                        >
                                                    </li>
                                                </ul>
                                            </div>
                                            <div class="dropdown-inner">
                                                <ul class="link-list">
                                                    <li>
                                                        <a href="/signin"
                                                            ><em
                                                                class="icon ni ni-signout"
                                                            ></em
                                                            ><span
                                                                >Sign out</span
                                                            ></a
                                                        >
                                                    </li>
                                                </ul>
                                            </div>
                                        </div>
                                    </li>
                                </ul>
                            </div>
                            <!-- .nk-header-tools -->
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
                                <div class="nk-block-between g-3">
                                    <div class="nk-block-head-content">
                                        <h3 class="nk-block-title page-title">
                                            Fee Cost Analysis
                                        </h3>
                                        <div class="nk-block-des text-soft">
                                            <p>You have total 12,835 orders.</p>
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
                                                            href="#"
                                                            class="btn btn-white btn-dim btn-outline-light"
                                                            ><em
                                                                class="icon ni ni-download-cloud"
                                                            ></em
                                                            ><span
                                                                >Export</span
                                                            ></a
                                                        >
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
                            <div class="nk-block">
                                <div class="card card-stretch">
                                    <div class="card-inner-group">
                                        <div class="card-inner">
                                            <div class="card-title-group">
                                                <div class="card-title">
                                                    <h5 class="title">
                                                        All Orders
                                                    </h5>
                                                </div>
                                                <div class="card-tools me-n1">
                                                    <ul
                                                        class="btn-toolbar gx-1"
                                                    >
                                                        <li>
                                                            <a
                                                                href="#"
                                                                class="search-toggle toggle-search btn btn-icon"
                                                                data-target="search"
                                                                ><em
                                                                    class="icon ni ni-search"
                                                                ></em
                                                            ></a>
                                                        </li>
                                                        <!-- li -->
                                                        <li
                                                            class="btn-toolbar-sep"
                                                        ></li>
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
                                                                    <div
                                                                        class="badge badge-circle bg-primary"
                                                                    >
                                                                        4
                                                                    </div>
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
                                                                            >Advance
                                                                            Filter</span
                                                                        >
                                                                        <div
                                                                            class="dropdown"
                                                                        >
                                                                            <a
                                                                                href="#"
                                                                                class="link link-light"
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
                                                                            class="row gx-6 gy-4"
                                                                        >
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
                                                                                        class="form-select js-select2"
                                                                                    >
                                                                                        <option
                                                                                            value="any"
                                                                                        >
                                                                                            Any
                                                                                            Type
                                                                                        </option>
                                                                                        <option
                                                                                            value="deposit"
                                                                                        >
                                                                                            Deposit
                                                                                        </option>
                                                                                        <option
                                                                                            value="buy"
                                                                                        >
                                                                                            Buy
                                                                                            Coin
                                                                                        </option>
                                                                                        <option
                                                                                            value="sell"
                                                                                        >
                                                                                            Sell
                                                                                            Coin
                                                                                        </option>
                                                                                        <option
                                                                                            value="transfer"
                                                                                        >
                                                                                            Transfer
                                                                                        </option>
                                                                                        <option
                                                                                            value="withdraw"
                                                                                        >
                                                                                            Withdraw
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
                                                                                        >Status</label
                                                                                    >
                                                                                    <select
                                                                                        class="form-select js-select2"
                                                                                    >
                                                                                        <option
                                                                                            value="any"
                                                                                        >
                                                                                            Any
                                                                                            Status
                                                                                        </option>
                                                                                        <option
                                                                                            value="pending"
                                                                                        >
                                                                                            Pending
                                                                                        </option>
                                                                                        <option
                                                                                            value="cancel"
                                                                                        >
                                                                                            Cancel
                                                                                        </option>
                                                                                        <option
                                                                                            value="process"
                                                                                        >
                                                                                            Process
                                                                                        </option>
                                                                                        <option
                                                                                            value="completed"
                                                                                        >
                                                                                            Completed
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
                                                                                        >Pay
                                                                                        Currency</label
                                                                                    >
                                                                                    <select
                                                                                        class="form-select js-select2"
                                                                                    >
                                                                                        <option
                                                                                            value="any"
                                                                                        >
                                                                                            Any
                                                                                            Coin
                                                                                        </option>
                                                                                        <option
                                                                                            value="bitcoin"
                                                                                        >
                                                                                            Bitcoin
                                                                                        </option>
                                                                                        <option
                                                                                            value="ethereum"
                                                                                        >
                                                                                            Ethereum
                                                                                        </option>
                                                                                        <option
                                                                                            value="litecoin"
                                                                                        >
                                                                                            Litecoin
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
                                                                                        >Method</label
                                                                                    >
                                                                                    <select
                                                                                        class="form-select js-select2"
                                                                                    >
                                                                                        <option
                                                                                            value="any"
                                                                                        >
                                                                                            Any
                                                                                            Method
                                                                                        </option>
                                                                                        <option
                                                                                            value="paypal"
                                                                                        >
                                                                                            PayPal
                                                                                        </option>
                                                                                        <option
                                                                                            value="bank"
                                                                                        >
                                                                                            Bank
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
                                                                                    <div
                                                                                        class="custom-control custom-control-sm custom-checkbox"
                                                                                    >
                                                                                        <input
                                                                                            type="checkbox"
                                                                                            class="custom-control-input"
                                                                                            id="includeDel"
                                                                                        />
                                                                                        <label
                                                                                            class="custom-control-label"
                                                                                            for="includeDel"
                                                                                        >
                                                                                            Including
                                                                                            Deleted</label
                                                                                        >
                                                                                    </div>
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
                                                                            >Reset
                                                                            Filter</a
                                                                        >
                                                                        <a
                                                                            href="#savedFilter"
                                                                            data-bs-toggle="modal"
                                                                            >Save
                                                                            Filter</a
                                                                        >
                                                                    </div>
                                                                </div>
                                                                <!-- .filter-wg -->
                                                            </div>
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
                                                                    <ul
                                                                        class="link-check"
                                                                    >
                                                                        <li>
                                                                            <span
                                                                                >Show</span
                                                                            >
                                                                        </li>
                                                                        <li
                                                                            class="active"
                                                                        >
                                                                            <a
                                                                                href="#"
                                                                                >10</a
                                                                            >
                                                                        </li>
                                                                        <li>
                                                                            <a
                                                                                href="#"
                                                                                >20</a
                                                                            >
                                                                        </li>
                                                                        <li>
                                                                            <a
                                                                                href="#"
                                                                                >50</a
                                                                            >
                                                                        </li>
                                                                    </ul>
                                                                    <ul
                                                                        class="link-check"
                                                                    >
                                                                        <li>
                                                                            <span
                                                                                >Order</span
                                                                            >
                                                                        </li>
                                                                        <li
                                                                            class="active"
                                                                        >
                                                                            <a
                                                                                href="#"
                                                                                >DESC</a
                                                                            >
                                                                        </li>
                                                                        <li>
                                                                            <a
                                                                                href="#"
                                                                                >ASC</a
                                                                            >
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
                                                <!-- .card-tools -->
                                                <div
                                                    class="card-search search-wrap"
                                                    data-search="search"
                                                >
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
                                                            placeholder="Quick search by transaction"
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
                                                <!-- .card-search -->
                                            </div>
                                            <!-- .card-title-group -->
                                        </div>
                                        <!-- .card-inner -->
                                        <div class="card-inner p-0">
                                            <div class="nk-tb-list nk-tb-tnx">
                                                <div
                                                    class="nk-tb-item nk-tb-head"
                                                >
                                                    <div class="nk-tb-col">
                                                        <span>Details</span>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span>Source</span>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span>Order</span>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span>Amount</span>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span>Balance</span>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <span
                                                            class="sub-text d-none d-md-block"
                                                            >Status</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    ></div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-success-dim text-success"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Deposited
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-success"
                                                            >Deposit</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-success d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-success d-none d-md-inline-flex"
                                                            >Completed</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-warning-dim text-warning"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Withdrawal
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-warning"
                                                            >Withdrawal</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-success d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-warning d-none d-md-inline-flex"
                                                            >Upcoming</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-info-dim text-info"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Credited
                                                                    Profits</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-info"
                                                            >Profit</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-info d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-info d-none d-md-inline-flex"
                                                            >Pending</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-danger-dim text-danger"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Withdrawal
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-danger"
                                                            >Withdrawal</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-success d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-danger d-none d-md-inline-flex"
                                                            >Rejected</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-warning-dim text-warning"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Deposited
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-warning"
                                                            >Deposit</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-warning d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-warning d-none d-md-inline-flex"
                                                            >Pending</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-warning-dim text-warning"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Withdrawal
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-warning"
                                                            >Withdrawal</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-success d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-warning d-none d-md-inline-flex"
                                                            >Upcoming</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-info-dim text-info"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Credited
                                                                    Profits</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-info"
                                                            >Profit</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-info d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-info d-none d-md-inline-flex"
                                                            >Pending</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-danger-dim text-danger"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Withdrawal
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-danger"
                                                            >Withdrawal</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-success d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-danger d-none d-md-inline-flex"
                                                            >Rejected</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <div class="nk-tb-item">
                                                    <div class="nk-tb-col">
                                                        <div
                                                            class="nk-tnx-type"
                                                        >
                                                            <div
                                                                class="nk-tnx-type-icon bg-warning-dim text-warning"
                                                            >
                                                                <em
                                                                    class="icon ni ni-arrow-up-right"
                                                                ></em>
                                                            </div>
                                                            <div
                                                                class="nk-tnx-type-text"
                                                            >
                                                                <span
                                                                    class="tb-lead"
                                                                    >Deposited
                                                                    Funds</span
                                                                >
                                                                <span
                                                                    class="tb-date"
                                                                    >18/10/2019
                                                                    12:04
                                                                    PM</span
                                                                >
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >Using PayPal
                                                            Account</span
                                                        >
                                                        <span class="tb-sub"
                                                            >mypay*****com</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span
                                                            class="tb-lead-sub"
                                                            >YWLX52JG73</span
                                                        >
                                                        <span
                                                            class="badge badge-dot bg-warning"
                                                            >Deposit</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="tb-amount"
                                                            >+ 0.010201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >1290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end tb-col-sm"
                                                    >
                                                        <span class="tb-amount"
                                                            >1.30910201
                                                            <span
                                                                >BTC</span
                                                            ></span
                                                        >
                                                        <span
                                                            class="tb-amount-sm"
                                                            >101290.49 USD</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-status"
                                                    >
                                                        <div
                                                            class="dot dot-warning d-md-none"
                                                        ></div>
                                                        <span
                                                            class="badge badge-sm badge-dim bg-outline-warning d-none d-md-inline-flex"
                                                            >Pending</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col nk-tb-col-tools"
                                                    >
                                                        <ul
                                                            class="nk-tb-actions gx-2"
                                                        >
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon"
                                                                    data-bs-toggle="tooltip"
                                                                    data-bs-placement="top"
                                                                    title="Approve"
                                                                    ><em
                                                                        class="icon ni ni-done"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li
                                                                class="nk-tb-action-hidden"
                                                            >
                                                                <a
                                                                    href="#tranxDetails"
                                                                    data-bs-toggle="modal"
                                                                    class="bg-white btn btn-sm btn-outline-light btn-icon btn-tooltip"
                                                                    title="Details"
                                                                    ><em
                                                                        class="icon ni ni-eye"
                                                                    ></em
                                                                ></a>
                                                            </li>
                                                            <li>
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="dropdown-toggle bg-white btn btn-sm btn-outline-light btn-icon"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end"
                                                                    >
                                                                        <ul
                                                                            class="link-list-opt"
                                                                        >
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-done"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Approve</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-cross-round"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Reject</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-repeat"
                                                                                    ></em
                                                                                    ><span
                                                                                        >Check</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                            <li>
                                                                                <a
                                                                                    href="#tranxDetails"
                                                                                    data-bs-toggle="modal"
                                                                                    ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    ><span
                                                                                        >View
                                                                                        Details</span
                                                                                    ></a
                                                                                >
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </li>
                                                        </ul>
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                            </div>
                                            <!-- .nk-tb-list -->
                                        </div>
                                        <!-- .card-inner -->
                                        <div class="card-inner">
                                            <ul
                                                class="pagination justify-content-center justify-content-md-start"
                                            >
                                                <li class="page-item">
                                                    <a
                                                        class="page-link"
                                                        href="#"
                                                        >Prev</a
                                                    >
                                                </li>
                                                <li class="page-item">
                                                    <a
                                                        class="page-link"
                                                        href="#"
                                                        >1</a
                                                    >
                                                </li>
                                                <li class="page-item">
                                                    <a
                                                        class="page-link"
                                                        href="#"
                                                        >2</a
                                                    >
                                                </li>
                                                <li class="page-item">
                                                    <span class="page-link"
                                                        ><em
                                                            class="icon ni ni-more-h"
                                                        ></em
                                                    ></span>
                                                </li>
                                                <li class="page-item">
                                                    <a
                                                        class="page-link"
                                                        href="#"
                                                        >6</a
                                                    >
                                                </li>
                                                <li class="page-item">
                                                    <a
                                                        class="page-link"
                                                        href="#"
                                                        >7</a
                                                    >
                                                </li>
                                                <li class="page-item">
                                                    <a
                                                        class="page-link"
                                                        href="#"
                                                        >Next</a
                                                    >
                                                </li>
                                            </ul>
                                        </div>
                                        <!-- .card-inner -->
                                    </div>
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
    <!-- select region modal -->
    <div class="modal fade" tabindex="-1" role="dialog" id="region">
        <div class="modal-dialog modal-lg" role="document">
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-md">
                    <h5 class="title mb-4">Select Your Countryy</h5>
                    <div class="nk-country-region">
                        <ul class="country-list text-center gy-2">
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/arg.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Argentina</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/aus.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Australia</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/bangladesh.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Bangladesh</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/canada.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >Canada <small>(English)</small></span
                                    >
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/china.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >Centrafricaine</span
                                    >
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/china.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">China</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/french.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">France</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/germany.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Germany</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/iran.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Iran</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/italy.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Italy</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/mexico.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">México</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/philipine.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >Philippines</span
                                    >
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/portugal.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Portugal</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/s-africa.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >South Africa</span
                                    >
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/spanish.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name">Spain</span>
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/switzerland.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >Switzerland</span
                                    >
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/uk.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >United Kingdom</span
                                    >
                                </a>
                            </li>
                            <li>
                                <a href="#" class="country-item">
                                    <img
                                        src="/images/flags/english.png"
                                        alt=""
                                        class="country-flag"
                                    />
                                    <span class="country-name"
                                        >United State</span
                                    >
                                </a>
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
    <!-- Modal Default -->
    <div class="modal fade" tabindex="-1" id="tranxDetails">
        <div class="modal-dialog modal-lg" role="document">
            <div class="modal-content">
                <a
                    href="#"
                    class="close"
                    data-bs-dismiss="modal"
                    aria-label="Close"
                >
                    <em class="icon ni ni-cross"></em>
                </a>
                <div class="modal-body modal-body-md">
                    <div class="nk-modal-head mb-3 mb-sm-5">
                        <h4 class="nk-modal-title title">
                            Transaction
                            <small class="text-primary">#TNX67234</small>
                        </h4>
                    </div>
                    <div class="nk-tnx-details">
                        <div class="nk-block-between flex-wrap g-3">
                            <div class="nk-tnx-type">
                                <div
                                    class="nk-tnx-type-icon bg-warning text-white"
                                >
                                    <em class="icon ni ni-arrow-up-right"></em>
                                </div>
                                <div class="nk-tnx-type-text">
                                    <h5 class="title">+ 0.004560 BTC</h5>
                                    <span class="sub-text mt-n1"
                                        >15 Oct, 2019 09:45 PM</span
                                    >
                                </div>
                            </div>
                            <ul class="align-center flex-wrap gx-3">
                                <li>
                                    <span class="badge badge-sm bg-success"
                                        >Completed</span
                                    >
                                </li>
                            </ul>
                        </div>
                        <div class="nk-modal-head mt-sm-5 mt-4 mb-4">
                            <h5 class="title">Transaction Info</h5>
                        </div>
                        <div class="row gy-3">
                            <div class="col-lg-6">
                                <span class="sub-text">Order ID</span>
                                <span class="caption-text">YWLX52JG73</span>
                            </div>
                            <div class="col-lg-6">
                                <span class="sub-text">Reference ID</span>
                                <span class="caption-text text-break"
                                    >NIY9TB2JG73YWLXPYM2U8HR</span
                                >
                            </div>
                            <div class="col-lg-6">
                                <span class="sub-text">Transaction Fee</span>
                                <span class="caption-text">0.000002 BTC</span>
                            </div>
                            <div class="col-lg-6">
                                <span class="sub-text">Amount</span>
                                <span class="caption-text">0.004560 BTC</span>
                            </div>
                        </div>
                        <!-- .row -->
                        <div class="nk-modal-head mt-sm-5 mt-4 mb-4">
                            <h5 class="title">Transaction Details</h5>
                        </div>
                        <div class="row gy-3">
                            <div class="col-lg-6">
                                <span class="sub-text">Transaction Type</span>
                                <span class="caption-text">Deposit</span>
                            </div>
                            <div class="col-lg-6">
                                <span class="sub-text">Payment Gateway</span>
                                <span class="caption-text align-center"
                                    >CoinPayments
                                    <span
                                        class="badge bg-primary ms-2 text-white"
                                        >Online Gateway</span
                                    ></span
                                >
                            </div>
                            <div class="col-lg-6">
                                <span class="sub-text">Payment From</span>
                                <span class="caption-text text-break"
                                    >1xA058106537340385c87d264f93</span
                                >
                            </div>
                            <div class="col-lg-6">
                                <span class="sub-text">Payment To</span>
                                <span class="caption-text text-break"
                                    >1x0385c87d264A05810653734f93</span
                                >
                            </div>
                            <div class="col-lg-12">
                                <span class="sub-text">Transaction Hash</span>
                                <span class="caption-text text-break"
                                    >Tx156d3342d5c87d264f9359200xa058106537340385c87d264f93</span
                                >
                            </div>
                            <div class="col-lg-12">
                                <span class="sub-text">Details</span>
                                <span class="caption-text"
                                    >Deposit Fund for Investment</span
                                >
                            </div>
                        </div>
                        <!-- .row -->
                    </div>
                    <!-- .nk-tnx-details -->
                </div>
                <!-- .modal-body -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modal-dialog -->
    </div>
    <!-- .modal -->
    <!-- Modal Default -->
    <div class="modal fade" tabindex="-1" id="savedFilter">
        <div class="modal-dialog" role="document">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Modal Title</h5>
                    <a
                        href="#"
                        class="close"
                        data-bs-dismiss="modal"
                        aria-label="Close"
                    >
                        <em class="icon ni ni-cross"></em>
                    </a>
                </div>
                <div class="modal-body">
                    <p>
                        Lorem ipsum dolor sit amet consectetur adipisicing elit.
                        Voluptatem similique earum necessitatibus nesciunt! Quia
                        id expedita asperiores voluptatem odit quis fugit
                        sapiente assumenda sunt voluptatibus atque facere autem,
                        omnis explicabo.
                    </p>
                </div>
                <div class="modal-footer bg-light">
                    <span class="sub-text">Modal Footer Text</span>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup lang="ts">
import MainMenu from "../../shared/components/MainMenu.vue";
</script>

<style scoped></style>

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
                            <UserMenu />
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
                                <div class="nk-block-between">
                                    <div class="nk-block-head-content">
                                        <h3 class="nk-block-title page-title">
                                            Users Lists
                                        </h3>
                                        <div class="nk-block-des text-soft">
                                            <p>
                                                You have total
                                                {{ userCount }} users.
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
                                                    <!--
                                                <li>
                                                    <a
                                                        href="#"
                                                        class="btn btn-white btn-outline-light"
                                                        ><em
                                                            class="icon ni ni-download-cloud"
                                                        ></em
                                                        ><span
                                                            >Export</span
                                                        ></a
                                                    >
                                                </li>
                                                -->
                                                    <li
                                                        class="nk-block-tools-opt d-none d-sm-block"
                                                    >
                                                        <a
                                                            href="#"
                                                            @click.prevent="openCreateForm()"
                                                            class="btn btn-primary"
                                                            ><em
                                                                class="icon ni ni-plus"
                                                            ></em
                                                            ><span
                                                                data-bs-toggle="modal"
                                                                data-bs-target="#profile-edit"
                                                                >Add User</span
                                                            ></a
                                                        >
                                                    </li>
                                                    <li
                                                        class="nk-block-tools-opt d-block d-sm-none"
                                                    >
                                                        <a
                                                            href="#"
                                                            class="btn btn-icon btn-primary"
                                                            ><em
                                                                class="icon ni ni-plus"
                                                            ></em
                                                        ></a>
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
                                                <div class="card-tools"></div>
                                                <!-- .card-tools -->
                                                <div class="card-tools me-n1">
                                                    <ul
                                                        class="btn-toolbar gx-1"
                                                    >
                                                        <li>
                                                            <a
                                                                href="#"
                                                                class="btn btn-icon search-toggle toggle-search"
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
                                                                                            >Filter
                                                                                            Users</span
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
                                                                                                        >Role</label
                                                                                                    >
                                                                                                    <select
                                                                                                        class="form-select js-select2"
                                                                                                    >
                                                                                                        <option
                                                                                                            value="any"
                                                                                                        >
                                                                                                            Super
                                                                                                            Admin
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="investor"
                                                                                                        >
                                                                                                            Admin
                                                                                                            (CFS
                                                                                                            Internal)
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="seller"
                                                                                                        >
                                                                                                            Admin
                                                                                                            (Bank/Client-Side)
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="buyer"
                                                                                                        >
                                                                                                            User
                                                                                                            (Bank/Client-Side)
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
                                                                                                            value="active"
                                                                                                        >
                                                                                                            Active
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="pending"
                                                                                                        >
                                                                                                            Pending
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="suspend"
                                                                                                        >
                                                                                                            Suspend
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="deleted"
                                                                                                        >
                                                                                                            Deleted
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
                                                                                            href="#"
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
                                        <!-- .card-inner -->
                                        <div class="card-inner p-0">
                                            <div class="nk-tb-list nk-tb-ulist">
                                                <div
                                                    class="nk-tb-item nk-tb-head"
                                                >
                                                    <div
                                                        class="nk-tb-col nk-tb-col-check"
                                                    >
                                                        <div
                                                            class="custom-control custom-control-sm custom-checkbox notext"
                                                        >
                                                            <input
                                                                type="checkbox"
                                                                class="custom-control-input"
                                                                id="uid"
                                                            />
                                                            <label
                                                                class="custom-control-label"
                                                                for="uid"
                                                            ></label>
                                                        </div>
                                                    </div>
                                                    <div class="nk-tb-col">
                                                        <span class="sub-text"
                                                            >User</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-md"
                                                    >
                                                        <span class="sub-text"
                                                            >Company</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-md"
                                                    >
                                                        <span class="sub-text"
                                                            >Phone</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span class="sub-text"
                                                            >Verified</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span class="sub-text"
                                                            >Last Login</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-md"
                                                    >
                                                        <span class="sub-text"
                                                            >Status</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-md"
                                                    >
                                                        <span class="sub-text"
                                                            >Type</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col text-end"
                                                    >
                                                        <span class="sub-text"
                                                            >Actions</span
                                                        >
                                                    </div>
                                                </div>
                                                <!-- .nk-tb-item -->
                                                <template
                                                    v-for="user in users"
                                                    :key="user.id"
                                                >
                                                    <div class="nk-tb-item">
                                                        <div
                                                            class="nk-tb-col nk-tb-col-check"
                                                        >
                                                            <div
                                                                class="custom-control custom-control-sm custom-checkbox notext"
                                                            >
                                                                <input
                                                                    type="checkbox"
                                                                    class="custom-control-input"
                                                                    id="uid10"
                                                                />
                                                                <label
                                                                    class="custom-control-label"
                                                                    for="uid10"
                                                                ></label>
                                                            </div>
                                                        </div>
                                                        <div class="nk-tb-col">
                                                            <div
                                                                class="user-card"
                                                            >
                                                                <div
                                                                    class="user-avatar bg-purple"
                                                                >
                                                                    <span>{{
                                                                        getInitials(
                                                                            user,
                                                                        )
                                                                    }}</span>
                                                                </div>
                                                                <div
                                                                    class="user-info"
                                                                >
                                                                    <span
                                                                        class="tb-lead"
                                                                    >
                                                                        {{
                                                                            user.firstname
                                                                        }}
                                                                        {{
                                                                            user.lastname
                                                                        }}
                                                                        <span
                                                                            class="dot dot-success d-md-none ms-1"
                                                                        ></span
                                                                    ></span>
                                                                    <span>
                                                                        {{
                                                                            user.email
                                                                        }}
                                                                    </span>
                                                                </div>
                                                            </div>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-md"
                                                        >
                                                            <span>
                                                                {{
                                                                    user.client
                                                                        .name
                                                                }}
                                                            </span>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-md"
                                                        >
                                                            <span>
                                                                {{
                                                                    user.telephone
                                                                }}
                                                            </span>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-lg"
                                                        >
                                                            <ul
                                                                class="list-status"
                                                            >
                                                                <li>
                                                                    <em
                                                                        class="icon text-success ni ni-check-circle"
                                                                    ></em>
                                                                    <span
                                                                        >Email</span
                                                                    >
                                                                </li>
                                                            </ul>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-lg"
                                                        >
                                                            <span>{{ formatDate(user.last_login) || "Never logged in" }}</span>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-md"
                                                        >
                                                            <span
                                                                class="tb-status text-success"
                                                                >Active</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-lg"
                                                        >
                                                            <span>{{
                                                                user.type
                                                            }}</span>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col nk-tb-col-tools"
                                                        >
                                                            <ul
                                                                class="nk-tb-actions gx-1"
                                                            >
                                                                <li>
                                                                    <div
                                                                        class="drodown"
                                                                    >
                                                                        <a
                                                                            href="#"
                                                                            class="dropdown-toggle btn btn-icon btn-trigger"
                                                                            data-bs-toggle="dropdown"
                                                                            ><em
                                                                                class="icon ni ni-more-h"
                                                                            ></em
                                                                        ></a>
                                                                        <div
                                                                            class="dropdown-menu dropdown-menu-end"
                                                                        >
                                                                            <ul
                                                                                class="link-list-opt no-bdr"
                                                                            >
                                                                                <li>
                                                                                    <a
                                                                                        href="#"
                                                                                        @click.prevent="
                                                                                            loadUser(
                                                                                                user.id,
                                                                                            )
                                                                                        "
                                                                                        ><em
                                                                                            class="icon ni ni-eye"
                                                                                        ></em
                                                                                        ><span
                                                                                            >View
                                                                                            Details</span
                                                                                        ></a
                                                                                    >
                                                                                </li>
                                                                                <!--
                                                                                <li>
                                                                                    <a
                                                                                        href="#"
                                                                                        ><em
                                                                                            class="icon ni ni-repeat"
                                                                                        ></em
                                                                                        ><span
                                                                                            >Transaction</span
                                                                                        ></a
                                                                                    >
                                                                                </li>
                                                                                -->
                                                                                <li>
                                                                                    <a
                                                                                        href="#"
                                                                                        ><em
                                                                                            class="icon ni ni-activity-round"
                                                                                        ></em
                                                                                        ><span
                                                                                            >Activities</span
                                                                                        ></a
                                                                                    >
                                                                                </li>
                                                                                <li
                                                                                    class="divider"
                                                                                ></li>
                                                                                <li>
                                                                                    <a
                                                                                        href="#"
                                                                                        ><em
                                                                                            class="icon ni ni-shield-star"
                                                                                        ></em
                                                                                        ><span
                                                                                            >Reset
                                                                                            Password</span
                                                                                        ></a
                                                                                    >
                                                                                </li>
                                                                                <!--
                                                                                <li>
                                                                                    <a
                                                                                        href="#"
                                                                                        ><em
                                                                                            class="icon ni ni-shield-off"
                                                                                        ></em
                                                                                        ><span
                                                                                            >Reset
                                                                                            2FA</span
                                                                                        ></a
                                                                                    >
                                                                                </li>
                                                                                -->
                                                                                <li>
                                                                                    <a
                                                                                        href="#"
                                                                                        ><em
                                                                                            class="icon ni ni-na"
                                                                                        ></em
                                                                                        ><span
                                                                                            >Suspend
                                                                                            User</span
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
                                                </template>
                                                <!-- .nk-tb-item -->
                                            </div>
                                            <!-- .nk-tb-list -->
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
                    <h5 class="title">{{ mode === "create" ? "New User" : "Update User" }}</h5>
                    <ul class="nk-nav nav nav-tabs">
                        <li class="nav-item">
                            <a
                                class="nav-link active"
                                data-bs-toggle="tab"
                                href="#personal"
                                >Information</a
                            >
                        </li>
                        <!--
                        <li class="nav-item">
                            <a
                                class="nav-link"
                                data-bs-toggle="tab"
                                href="#address"
                                >Role</a
                            >
                        </li>-->
                    </ul>
                    <!-- .nav-tabs -->
                    <div class="tab-content">
                        <form @submit.prevent="handleSubmit">
                            <div class="tab-pane active" id="personal">
                                <div class="row gy-4">
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="full-name"
                                                >First Name</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.firstname"
                                                class="form-control form-control-lg"
                                                id="full-name"
                                                value=""
                                                placeholder="Enter firstname"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="display-name"
                                                >Last Name</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.lastname"
                                                class="form-control form-control-lg"
                                                id="display-name"
                                                value=""
                                                placeholder="Enter display name"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="phone-no"
                                                >Phone Number</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.telephone"
                                                class="form-control form-control-lg"
                                                id="phone-no"
                                                value=""
                                                placeholder="Phone Number"
                                            />
                                        </div>
                                    </div>
                                    <input
                                        type="hidden"
                                        v-model="form.passwd"
                                        class="form-control form-control-lg"
                                        id="passwd"
                                        placeholder=""
                                    />
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="birth-day"
                                                >Valid Email</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.email"
                                                class="form-control form-control-lg"
                                                id="email"
                                                placeholder="Enter a valid email"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="address-county"
                                                >Company</label
                                            >
                                            <select
                                                class="form-select"
                                                id="company"
                                                data-ui="lg"
                                                v-model="form.client_id"
                                            >
                                                <option
                                                    v-for="client in clients"
                                                    :value="client.id"
                                                >
                                                    {{ client.name }}
                                                </option>
                                            </select>
                                        </div>
                                    </div>

                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="address-county"
                                                >Type</label
                                            >

                                            <select
                                              class="form-select"
                                              id="address-county"
                                              data-ui="lg"
                                              v-model="form.type"
                                            >
                                              <option
                                                v-for="role in visibleRoles"
                                                :key="role.value"
                                                :value="role.value"
                                              >
                                                {{ role.label }}
                                              </option>
                                            </select>

                                        </div>
                                    </div>
                                    <!--
                                    <div class="col-12">
                                        <div
                                            class="custom-control custom-switch"
                                        >
                                            <input
                                                type="checkbox"
                                                class="custom-control-input"
                                                id="latest-sale"
                                            />
                                            <label
                                                class="custom-control-label"
                                                for="latest-sale"
                                                >Activate after creation
                                            </label>
                                        </div>
                                    </div>
                                    -->
                                    <div class="col-12">
                                        <ul
                                            class="align-center flex-wrap flex-sm-nowrap gx-4 gy-2"
                                        >
                                            <li>
                                                <button
                                                    type="submit"
                                                    class="btn btn-lg btn-primary"
                                                    data-bs-dismiss="modal"
                                                >
                                                    {{ mode === "create" ? "Create User" : "Update User" }}
                                                </button>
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
                        </form>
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
import { ref, onMounted, computed } from "vue";
import { useDate } from "../../shared/util/Date";
import { UserService } from "../../shared/service/UserService";
import { ClientService } from "../../shared/service/ClientService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";
import { useAuthStore } from "../../shared/store/Auth";

const form = ref({
    firstname: "",
    lastname: "",
    telephone: "",
    email: "",
    passwd: "NOT_YET_DEFINED",
    type: "",
    client_id: "",
});
const users = ref([]); // Holds the user list
const user = ref(null); // Holds the user details
const clients = ref([]); // Holds the user list
const mode = ref<"create" | "update">("create");
const currentUserId = ref<number | null>(null);
const isSuperAdmin = ref(false);

const { createUser, updateUser, getUsers, getUserById } = UserService();
const { getClients } = ClientService();
const { formatDate } = useDate();

const allRoles = [
  { value: "SUPERUSER", label: "Super Admin", restricted: true },
  { value: "ADMIN-INTERNAL", label: "Admin (Internal)", restricted: true },
  { value: "ADMIN-EXTERNAL", label: "Admin (External)" },
  { value: "USER-INTERNAL", label: "User (Internal)", restricted: true},
  { value: "USER-EXTERNAL", label: "User (External)" },
];

const visibleRoles = computed(() =>
  allRoles.filter(role => isSuperAdmin.value || !role.restricted)
);

const auth = useAuthStore();

const loadUsers = async () => {
    users.value = await getUsers();
};

const loadUser = async (id: string) => {
    user.value = await getUserById(id);
    form.value = { ...user.value };
    const modalEl = document.getElementById("profile-edit");
    if (modalEl) {
        const modal = new bootstrap.Modal(modalEl);
        modal.show();
    }
    mode.value = "update";
    currentUserId.value = parseInt(id);
};

const loadClients = async () => {
    clients.value = await getClients();
};

const getInitials = (user: any) => {
    const f = user.firstname?.[0] || "";
    const l = user.lastname?.[0] || "";
    return (f + l).toUpperCase();
};

onMounted(async () => {
    auth.loadUserFromToken();
    isSuperAdmin.value = auth.user?.type === "SUPERUSER";

    auth.loadUserFromToken();
    await loadClients();
    await loadUsers();
    mode.value = "create";


});

function resetForm() {
  form.value = {
    firstname: "",
    lastname: "",
    telephone: "",
    email: "",
    passwd: "NOT_YET_DEFINED",
    type: "",
    client_id: ""
  };
}

function openCreateForm() {
  mode.value = "create";
  currentUserId.value = null;
  resetForm();
}

const handleSubmit = async () => {
    try {
      if (mode.value === "create") {
        const response = await createUser(form.value);
      }
      else if (mode.value === "update" && currentUserId.value !== null) {
        await updateUser(currentUserId.value, form.value);
      }
      await loadUsers();
    } catch (err) {
        console.error("Failed to submit form:", err);
    }
};
const userCount = computed(() => users.value.length);
</script>

<style></style>

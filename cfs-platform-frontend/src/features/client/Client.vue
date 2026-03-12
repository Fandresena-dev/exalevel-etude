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
                                            Companies List
                                        </h3>
                                        <div class="nk-block-des text-soft">
                                            <p>
                                                You have total
                                                {{ clientCount }} companies.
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
                                                                >Add
                                                                Company</span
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
                                                --></ul>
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
                                                    ></div>
                                                    <!-- .form-inline -->
                                                </div>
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
                                                                                            Companies</span
                                                                                        >
                                                                                    </div>
                                                                                    <div
                                                                                        class="dropdown-body dropdown-body-rg"
                                                                                    >
                                                                                        <div
                                                                                            class="row gx-6 gy-3"
                                                                                        >
                                                                                            <!--
                                                                                            <div
                                                                                                class="col-6"
                                                                                            >
                                                                                                <div
                                                                                                    class="form-group"
                                                                                                >
                                                                                                    <label
                                                                                                        class="overline-title overline-title-alt"
                                                                                                        >Card
                                                                                                        Type</label
                                                                                                    >
                                                                                                    <select
                                                                                                        class="form-select js-select2"
                                                                                                    >
                                                                                                        <option
                                                                                                            value="any"
                                                                                                        >
                                                                                                            Any
                                                                                                            Card
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="Visa"
                                                                                                        >
                                                                                                            Visa
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="Mastercard"
                                                                                                        >
                                                                                                            Mastercard
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="AmericanExpress"
                                                                                                        >
                                                                                                            American
                                                                                                            Express
                                                                                                        </option>
                                                                                                    </select>
                                                                                                </div>
                                                                                            </div>-->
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
                                                                                                            value="new"
                                                                                                        >
                                                                                                            New
                                                                                                        </option>
                                                                                                        <option
                                                                                                            value="active"
                                                                                                        >
                                                                                                            Active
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
                                                            placeholder="Search by name"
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
                                                                id="cid"
                                                            />
                                                            <label
                                                                class="custom-control-label"
                                                                for="cid"
                                                            ></label>
                                                        </div>
                                                    </div>
                                                    <div class="nk-tb-col">
                                                        <span class="sub-text"
                                                            >Name</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-sm"
                                                    >
                                                        <span class="sub-text"
                                                            >Email</span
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
                                                        class="nk-tb-col tb-col-xxl"
                                                    >
                                                        <span class="sub-text"
                                                            >Joined</span
                                                        >
                                                    </div>
                                                    <div
                                                        class="nk-tb-col tb-col-lg"
                                                    >
                                                        <span class="sub-text"
                                                            >Status</span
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
                                                <template
                                                    v-for="client in clients"
                                                    :key="client.id"
                                                >
                                                    <!-- .nk-tb-item -->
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
                                                                    id="cid1"
                                                                />
                                                                <label
                                                                    class="custom-control-label"
                                                                    for="cid1"
                                                                ></label>
                                                            </div>
                                                        </div>
                                                        <div class="nk-tb-col">
                                                            <router-link :to="{ name: 'client', params: { id: client.id } }">
                                                            <div
                                                                class="user-card"
                                                            >
                                                                <div
                                                                    class="user-avatar xs bg-primary"
                                                                >
                                                                    <span>{{
                                                                        getInitials(
                                                                            client,
                                                                        )
                                                                    }}</span>
                                                                </div>
                                                                <div
                                                                    class="user-name"
                                                                >
                                                                    <span
                                                                        class="tb-lead"
                                                                        >{{
                                                                            client.name
                                                                        }}
                                                                        <span
                                                                            class="dot dot-success d-lg-none ms-1"
                                                                        ></span
                                                                    ></span>
                                                                </div>
                                                            </div>
                                                            </router-link>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-sm"
                                                        >
                                                            <span
                                                                class="sub-text"
                                                                >{{
                                                                    client.email
                                                                }}
                                                            </span>
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-md"
                                                        >
                                                            <span
                                                                class="sub-text"
                                                                >{{
                                                                    client.telephone
                                                                }}</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-xxl"
                                                        >
                                                            <span
                                                                class="sub-text"
                                                                >..</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="nk-tb-col tb-col-lg"
                                                        >
                                                            <span
                                                                class="tb-status text-success"
                                                                >Active</span
                                                            >
                                                        </div>
                                                        <div
                                                            class="nk-tb-col nk-tb-col-tools"
                                                        >
                                                            <ul
                                                                class="nk-tb-actions gx-1"
                                                            >
                                                                <!--
                                                                <li
                                                                    class="nk-tb-action-hidden"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="btn btn-trigger btn-icon"
                                                                        data-bs-toggle="tooltip"
                                                                        data-bs-placement="top"
                                                                        title="Details"
                                                                    >
                                                                        <em
                                                                            class="icon ni ni-eye-fill"
                                                                        ></em>
                                                                    </a>
                                                                </li>

                                                                <li
                                                                    class="nk-tb-action-hidden"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="btn btn-trigger btn-icon"
                                                                        data-bs-toggle="tooltip"
                                                                        data-bs-placement="top"
                                                                        title="Send Email"
                                                                    >
                                                                        <em
                                                                            class="icon ni ni-mail-fill"
                                                                        ></em>
                                                                    </a>
                                                                </li>

                                                                <li
                                                                    class="nk-tb-action-hidden"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="btn btn-trigger btn-icon"
                                                                        data-bs-toggle="tooltip"
                                                                        data-bs-placement="top"
                                                                        title="Suspend"
                                                                    >
                                                                        <em
                                                                            class="icon ni ni-cross-fill-c"
                                                                        ></em>
                                                                    </a>
                                                                </li>
                                                                -->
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
                                                                                            loadClient(
                                                                                                client.id,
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
                                                                                <li>
                                                                                    <router-link :to="{ name: 'client', params: { id: client.id } }">
                                                                                        <em
                                                                                            class="icon ni ni-cart"
                                                                                        ></em
                                                                                        ><span
                                                                                            >Manage
                                                                                            license</span
                                                                                        >
                                                                                    </router-link>
                                                                                </li>
                                                                            </ul>
                                                                        </div>
                                                                    </div>
                                                                </li>
                                                            </ul>
                                                        </div>
                                                    </div>
                                                </template>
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
                    <h5 class="title">New Company</h5>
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
                    <form @submit.prevent="handleSubmit">
                        <div class="tab-content">
                            <!-- .tab-pane -->
                            <div class="tab-pane active" id="information">
                                <div class="row gy-4">
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="full-name"
                                                >Company Name</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.name"
                                                class="form-control form-control-lg"
                                                id="full-name"
                                                placeholder="Enter Company Name"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="display-name"
                                                >Address</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.address"
                                                class="form-control form-control-lg"
                                                id="display-name"
                                                placeholder="Enter Company Address"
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
                                                placeholder="Phone Number"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="birth-day"
                                                >Email</label
                                            >
                                            <input
                                                type="text"
                                                v-model="form.email"
                                                class="form-control form-control-lg"
                                                id="birth-day"
                                                placeholder="Enter Email Address"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="form-group">
                                            <label
                                                class="form-label"
                                                for="country"
                                                >Country</label
                                            >
                                            <select
                                                class="form-select"
                                                id="country"
                                                data-ui="lg"
                                                v-model="form.country_code"
                                            >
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
                                                for="license_type"
                                                >License Type</label
                                            >
                                            <select
                                                class="form-select"
                                                id="license_type"
                                                data-ui="lg"
                                                v-model="form.license_type"
                                            >
                                                <option value="BACKOFFICE">Backoffice (Free)</option>
                                                <option value="TOKEN">Token (Paid)</option>
                                                <option value="INTERNAL">Internal (For CFS Use)</option>
                                            </select>
                                        </div>
                                    </div>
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
                                                    {{ mode === "create" ? "Create Company" : "Update Company" }}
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
                            <!--
                        <div class="tab-pane" id="address">
                            <div class="row gy-4">
                                <div class="col-md-6">
                                    <div class="form-group">
                                        <label
                                            class="form-label"
                                            for="address-county"
                                            >Type</label
                                        >
                                        <select
                                            class="form-select js-select2"
                                            id="address-county"
                                            data-ui="lg"
                                        >
                                            <option>Super Admin</option>
                                            <option>Admin (Internal)</option>
                                            <option>Admin (External)</option>
                                            <option>Normal</option>
                                        </select>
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
                                                >Create User</a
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
                        </div>-->
                            <!-- .tab-pane -->
                        </div>
                    </form>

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
import { ClientService } from "../../shared/service/ClientService";
import { MetaDataService } from "../../shared/service/MetaDataService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

const form = ref({
    name: "",
    telephone: "",
    email: "",
    address: "",
    country_code: "",
    license_type: "",
    /*     license: {
        is_mcard_reconc_settle_issu_included: false,
        is_mcard_reconc_settle_acquir_included: false,
        is_visa_reconc_settle_issu_included: false,
        is_visa_reconc_settle_acquir_included: false,
        is_upi_reconc_settle_issu_included: false,
        is_upi_reconc_settle_acquir_included: false,
        is_mcard_gov_annonc_included: false,
        is_mcard_gov_visa_business_included: false,
        is_visa_gov_annonc_included: false,
        is_visa_gov_visa_business_included: false,
        is_upi_gov_annonc_included: false,
        is_upi_gov_visa_business_included: false,
    },
    */

});
const clients = ref([]); // Holds the company list
const countries = ref([]);
const client = ref(null);
const mode = ref<"create" | "update">("create");
const currentClientId = ref<number | null>(null);
const { createClient, updateClient, getClients, getClientById } = ClientService();
const { getCountries } = MetaDataService();

/* Lifecycle Hooks */
onMounted(async () => {
    await loadClients();
    await loadCountries();
    mode.value = "create";
});

/* Private Methods */
const clientCount = computed(() => clients.value.length);

const loadClients = async () => {
    clients.value = await getClients();
};
const loadCountries = async () => {
    countries.value = await getCountries();
};

const loadClient = async (id: string) => {
    client.value = await getClientById(id);
    form.value = { ...client.value };
    const modalEl = document.getElementById("profile-edit");
    if (modalEl) {
        const modal = new bootstrap.Modal(modalEl);
        modal.show();
    }
    mode.value = "update";
    currentClientId.value = parseInt(id);
};

const getInitials = (client: any) => {
    const f = client.name?.[0] || "";
    const l = client.name?.[1] || "";
    return (f + l).toUpperCase();
};

function resetForm() {
  form.value = {
    name: "",
    telephone: "",
    email: "",
    address: "",
    country_code: "",
    license_type: "",
  };
}

function openCreateForm() {
  mode.value = "create";
  currentClientId.value = null;
  resetForm();
}

/* Event Handlers */
const handleSubmit = async () => {
    try {
      if (mode.value === "create") {
        const response = await createClient(form.value);
      }
      else if (mode.value === "update" && currentClientId.value !== null) {
        await updateClient(currentClientId.value, form.value);
      }
      await loadClients();
    } catch (err) {
        console.error("Failed to submit form:", err);
    }
};
</script>

<style scoped></style>

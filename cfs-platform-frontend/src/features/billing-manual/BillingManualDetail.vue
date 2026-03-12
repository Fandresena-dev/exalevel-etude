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
                                <template v-if="manual">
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
                                                    <span
                                                        class="nk-menu-text"
                                                        >{{
                                                            manual.country
                                                        }}</span
                                                    >
                                                </a>
                                            </li>
                                            <!-- .nk-menu-item -->
                                            <li class="nk-menu-item">
                                                <a
                                                    href="html/components.html"
                                                    class="nk-menu-link"
                                                >
                                                    <span
                                                        class="nk-menu-text"
                                                        >{{
                                                            manual.event_id
                                                        }}</span
                                                    >
                                                </a>
                                            </li>
                                            <!-- .nk-menu-item -->
                                        </ul>
                                        <!-- Menu -->
                                    </div>
                                </template>
                            </div>
                            <UserMenu />
                        </div>
                        <!-- .nk-header-wrap -->
                    </div>
                    <!-- .container-fliud -->
                </div>
                <!-- main header @e -->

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

                <!-- content @s -->
                <div class="nk-content nk-content-fluid">
                    <div class="container-xl wide-xl">
                        <template v-if="manual">
                            <div class="nk-content-body">
                                <div class="nk-block-head nk-block-head-sm">
                                    <div class="nk-block-between g-3">
                                        <div class="nk-block-head-content">
                                            <h3
                                                class="nk-block-title page-title"
                                            >
                                                Billing Manual/
                                                <strong
                                                    class="text-primary small"
                                                    >{{ manual.event_id }}
                                                </strong>
                                            </h3>
                                        </div>
                                        <div class="nk-block-head-content">
                                            <router-link
                                                :to="`/billing-manuals/mastercard/${countryCode}`"
                                                class="btn btn-outline-light bg-white d-none d-sm-inline-flex"
                                                ><em
                                                    class="icon ni ni-arrow-left"
                                                ></em
                                                ><span>Back</span>
                                            </router-link>
                                            <router-link
                                                to="/billing-manuals"
                                                class="btn btn-icon btn-outline-light bg-white d-inline-flex d-sm-none"
                                                ><em
                                                    class="icon ni ni-arrow-left"
                                                ></em>
                                            </router-link>
                                        </div>
                                    </div>
                                </div>
                                <!-- .nk-block-head -->
                                <div class="nk-block">
                                    <div class="row gy-5">
                                        <div class="col-lg-7">
                                            <div class="nk-block-head">
                                                <div
                                                    class="nk-block-head-content"
                                                >
                                                    <h5
                                                        class="nk-block-title title"
                                                    >
                                                        Event Information
                                                    </h5>
                                                    <p>
                                                        All informations related
                                                        to the event
                                                    </p>
                                                </div>
                                            </div>
                                            <div class="card">
                                                <ul
                                                    class="data-list is-compact"
                                                >
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Country
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual.country
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Event name
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .event_name
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Type
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .type
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Category
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .category
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Fee Type
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .fee_type
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Factor
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .factor
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Billing
                                                                frequency
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .billing_frequency
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Product
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .product
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Product sub-Type
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .product_sub_type
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Product Type
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .product_type
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Region
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .region
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Geography
                                                            </div>
                                                            <div
                                                                class="data-value text-break"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .geography
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                </ul>
                                            </div>
                                        </div>
                                        <!-- .col -->
                                        <div class="col-lg-5">
                                            <div class="nk-block-head">
                                                <div
                                                    class="nk-block-head-content"
                                                >
                                                    <h5
                                                        class="nk-block-title title"
                                                    >
                                                        Rates & Tiers
                                                    </h5>
                                                    <p></p>
                                                </div>
                                            </div>
                                            <!-- .nk-block-head -->
                                            <div>
                                                <div
                                                    class="d-flex flex-wrap gap-3 mt-3"
                                                >
                                                    <div
                                                        v-for="(
                                                            rate, index
                                                        ) in manual.event_detail
                                                            .rates"
                                                        :key="index"
                                                        class="border p-3 rounded shadow-sm"
                                                        style="
                                                            flex: 1 1 220px;
                                                            max-width: 250px;
                                                            min-width: 220px;
                                                            background-color: white;
                                                        "
                                                    >
                                                        <p class="mb-1">
                                                            <strong
                                                                >Rate:</strong
                                                            >
                                                            {{ rate.rate }}
                                                        </p>
                                                        <p class="mb-1">
                                                            <strong
                                                                >Issuer:</strong
                                                            >
                                                            {{
                                                                rate.issuer ||
                                                                "-"
                                                            }}
                                                        </p>
                                                        <p class="mb-1">
                                                            <strong
                                                                >Acquirer:</strong
                                                            >
                                                            {{
                                                                rate.acquirer ||
                                                                "-"
                                                            }}
                                                        </p>
                                                        <p class="mb-0">
                                                            <strong
                                                                >Currency:</strong
                                                            >
                                                            {{
                                                                rate.currency ||
                                                                "-"
                                                            }}
                                                        </p>
                                                    </div>
                                                    <div
                                                        v-for="(
                                                            tier, index
                                                        ) in manual.event_detail
                                                            .tiers"
                                                        :key="index"
                                                        class="border p-3 rounded shadow-sm"
                                                        style="
                                                            flex: 1 1 220px;
                                                            max-width: 250px;
                                                            min-width: 220px;
                                                            background-color: white;
                                                        "
                                                    >
                                                        <p class="mb-1">
                                                            <strong
                                                                >Tier:</strong
                                                            >
                                                            {{ tier.tier }}
                                                        </p>
                                                        <p class="mb-1">
                                                            <strong
                                                                >Tier ending value:</strong
                                                            >
                                                            {{
                                                                tier.ending_value ||
                                                                "-"
                                                            }}
                                                        </p>
                                                        <p class="mb-1">
                                                            <strong
                                                                >Rate:</strong
                                                            >
                                                            {{
                                                                tier.rate ||
                                                                "-"
                                                            }}
                                                        </p>
                                                        <p class="mb-0">
                                                            <strong
                                                                >Currency:</strong
                                                            >
                                                            {{
                                                                tier.currency ||
                                                                "-"
                                                            }}
                                                        </p>
                                                    </div>
                                                </div>
                                            </div>
                                            <!-- .card -->
                                        </div>
                                        <!-- .col -->

                                        <!-- .col -->
                                        <div class="col-lg-5" v-if="uploadInfo" >
                                            <div class="nk-block-head">
                                                <div
                                                    class="nk-block-head-content"
                                                >
                                                    <h5
                                                        class="nk-block-title title"
                                                    >
                                                        Upload Info
                                                    </h5>
                                                    <p>
                                                        Submission date, approve
                                                        date, status etc.
                                                    </p>
                                                </div>
                                            </div>
                                            <!-- .nk-block-head -->
                                            <div class="card">
                                                <ul
                                                    class="data-list is-compact"
                                                >
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Submitted By
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    uploadInfo.source
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Submitted At
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    new Date(
                                                                        uploadInfo.uploaded_at,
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
                                                                Status
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                <span
                                                                    class="badge badge-dim badge-sm"
                                                                    :class="
                                                                        isIncomplete(
                                                                            manual.id,
                                                                        )
                                                                            ? 'bg-outline-warning'
                                                                            : 'bg-outline-success'
                                                                    "
                                                                >
                                                                    {{
                                                                        isIncomplete(
                                                                            manual.id,
                                                                        )
                                                                            ? "Incomplete"
                                                                            : "Complete"
                                                                    }}
                                                                </span>
                                                            </div>
                                                        </div>
                                                    </li>
                                                </ul>
                                            </div>
                                            <!-- .card -->
                                        </div>
                                        <!-- .col -->
                                    </div>
                                    <!-- .row -->
                                </div>
                                <!-- .nk-block -->
                            </div>
                        </template>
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
                        <div class="upload-zone small bg-lighter">
                            <div class="dz-message" data-dz-message>
                                <span class="dz-message-text"
                                    ><span>Drag and drop</span> file here or
                                    <span>browse</span></span
                                >
                            </div>
                        </div>
                    </div>
                    <div class="nk-upload-list">
                        <h6 class="title">Uploaded Files</h6>
                        <div class="nk-upload-item">
                            <div class="nk-upload-icon">
                                <svg
                                    xmlns="http://www.w3.org/2000/svg"
                                    viewBox="0 0 72 72"
                                >
                                    <g>
                                        <rect
                                            x="16"
                                            y="14"
                                            width="40"
                                            height="44"
                                            rx="6"
                                            ry="6"
                                            style="fill: #7e95c4"
                                        />
                                        <rect
                                            x="32"
                                            y="17"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="22"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="27"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="32"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="37"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <path
                                            d="M35,14h2a0,0,0,0,1,0,0V43a1,1,0,0,1-1,1h0a1,1,0,0,1-1-1V14A0,0,0,0,1,35,14Z"
                                            style="fill: #fff"
                                        />
                                        <path
                                            d="M38.0024,42H33.9976A1.9976,1.9976,0,0,0,32,43.9976v2.0047A1.9976,1.9976,0,0,0,33.9976,48h4.0047A1.9976,1.9976,0,0,0,40,46.0024V43.9976A1.9976,1.9976,0,0,0,38.0024,42Zm-.0053,4H34V44h4Z"
                                            style="fill: #fff"
                                        />
                                    </g>
                                </svg>
                            </div>
                            <div class="nk-upload-info">
                                <div class="nk-upload-title">
                                    <span class="title"
                                        >dashlite-latest-version.zip</span
                                    >
                                </div>
                                <div class="nk-upload-size">25.49 MB</div>
                            </div>
                            <div class="nk-upload-action">
                                <a
                                    href="#"
                                    class="btn btn-icon btn-trigger"
                                    data-bs-dismiss="modal"
                                    ><em class="icon ni ni-trash"></em
                                ></a>
                            </div>
                        </div>
                        <div class="nk-upload-item">
                            <div class="nk-upload-icon">
                                <svg
                                    xmlns="http://www.w3.org/2000/svg"
                                    viewBox="0 0 72 72"
                                >
                                    <g>
                                        <path
                                            d="M50,61H22a6,6,0,0,1-6-6V22l9-11H50a6,6,0,0,1,6,6V55A6,6,0,0,1,50,61Z"
                                            style="fill: #599def"
                                        />
                                        <path
                                            d="M25,20.556A1.444,1.444,0,0,1,23.556,22H16l9-11h0Z"
                                            style="fill: #c2e1ff"
                                        />
                                        <rect
                                            x="27"
                                            y="31"
                                            width="18"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="27"
                                            y="36"
                                            width="18"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="27"
                                            y="41"
                                            width="18"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="27"
                                            y="46"
                                            width="12"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                    </g>
                                </svg>
                            </div>
                            <div class="nk-upload-info">
                                <div class="nk-upload-title">
                                    <span class="title"
                                        >Update work history.docx</span
                                    >
                                    <span class="meta">70% Done</span>
                                </div>
                                <div class="nk-upload-progress">
                                    <div class="progress progress-sm">
                                        <div
                                            class="progress-bar"
                                            data-progress="70"
                                        ></div>
                                    </div>
                                </div>
                            </div>
                            <div class="nk-upload-action">
                                <a
                                    href="#"
                                    class="btn btn-icon btn-trigger"
                                    data-bs-dismiss="modal"
                                    ><em class="icon ni ni-trash"></em
                                ></a>
                            </div>
                        </div>
                    </div>
                    <div class="nk-modal-action justify-end">
                        <ul class="btn-toolbar g-4 align-center">
                            <li>
                                <a href="#" class="link link-primary">Cancel</a>
                            </li>
                            <li>
                                <button class="btn btn-primary">
                                    Add Files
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
    import { ref, onMounted } from "vue";
    import { useRoute } from "vue-router";
    import { BillingManualService } from "../../shared/service/BillingManualService";
    import MainMenu from "../../shared/components/MainMenu.vue";
    import UserMenu from "../../shared/components/UserMenu.vue";

    const loading = ref(false);
    const route = useRoute();
    const manualId = Number(route.params.manual_id);       // ✅ cast number
    const countryCode = route.params.country_code as string;

    const { getBillingManualById, getMissingFields, getBillingManualUploadInfo } = BillingManualService();

    const manual = ref<any>(null);
    const uploadInfo = ref<any>(null);
    const incompleteIds = ref<Set<number>>(new Set());

    const loadBillingManual = async () => {
    try {
        manual.value = await getBillingManualById(manualId, countryCode); // ✅ renvoie directement l’objet
    } catch (err) {
        console.error("Erreur lors du chargement :", err);
    }
    };

    const loadMissingFields = async () => {
    try {
        const result = await getMissingFields(countryCode);               // ✅ filtre pays
        const ids = result.rows_with_missing.map((r: any) => r.id);
        incompleteIds.value = new Set(ids);
    } catch (error) {
        console.error("Failed to load missing fields", error);
    }
    };

    const loadUploadInfo = async () => {
    try {
        const result = await getBillingManualUploadInfo();
        uploadInfo.value = Array.isArray(result) ? (result[0] || null) : result;
    } catch (error) {
        console.error("Failed to load upload info", error);
    }
    };

    const isIncomplete = (id: number) => incompleteIds.value.has(id);

    onMounted(async () => {
        loading.value = true;
        await loadMissingFields();
        await loadBillingManual();
        await loadUploadInfo();
        loading.value = false;
    });
</script>

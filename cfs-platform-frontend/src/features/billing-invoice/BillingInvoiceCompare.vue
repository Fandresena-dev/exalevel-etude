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
                                        <li class="nk-menu-item">
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >{{countryCode}}</span
                                                >
                                            </a>
                                        </li>
                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item has-sub">
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >{{ clientName }}</span
                                                >
                                            </a>
                                        </li>
                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item">
                                            <a href="#" class="nk-menu-link">
                                                <span class="nk-menu-text"
                                                    >Comparator</span
                                                >
                                            </a>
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
                        <template v-if="invoice">
                            <div class="nk-content-body">
                                <div class="nk-block-head nk-block-head-sm">
                                    <div class="nk-block-between g-3">
                                        <div class="nk-block-head-content">
                                            <h3
                                                class="nk-block-title page-title"
                                            >
                                                Invoice comparator /
                                                <strong
                                                    class="text-primary small"
                                                    >{{ invoice.event_id }}
                                                </strong>
                                            </h3>
                                            <div>
                                                <span
                                                    class="badge bg-warning text-dark"
                                                    >Pending</span
                                                >
                                                = Awaiting manual review
                                            </div>
                                            <div>
                                                <span class="badge bg-success"
                                                    >Completed</span
                                                >
                                                = Invoice matched with billing
                                                manual
                                            </div>
                                        </div>
                                        <div class="nk-block-head-content">
                                            <router-link
                                                :to="`/billing-invoice/${countryCode}/${clientName}/comparators`"
                                                class="btn btn-outline-light bg-white d-none d-sm-inline-flex"
                                                ><em
                                                    class="icon ni ni-arrow-left"
                                                ></em
                                                ><span>Back</span>
                                            </router-link>
                                            <router-link
                                                to="/billing-invoice"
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
                                        <div class="col-lg-6">
                                            <div class="nk-block-head">
                                                <div
                                                    class="nk-block-head-content"
                                                >
                                                    <h5
                                                        class="nk-block-title title"
                                                    >
                                                        Invoice information
                                                    </h5>
                                                    <p>
                                                        All informations from
                                                        the uploaded excel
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
                                                                    invoice.country
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Event ID
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    invoice.event_id
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Event
                                                                description
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    invoice.description
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Quantity
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    invoice.quantity
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Rate
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                                :class="{
                                                                    'badge bg-danger text-white':
                                                                        manual
                                                                            ?.event_detail
                                                                            ?.rates?.[0]
                                                                            ?.rate !==
                                                                            undefined &&
                                                                        invoice.rate !==
                                                                            manual
                                                                                .event_detail
                                                                                .rates[0]
                                                                                .rate,
                                                                }"
                                                            >
                                                                {{
                                                                    invoice.rate
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>

                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Total
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    invoice.total
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                </ul>
                                            </div>
                                        </div>
                                        <!-- .col -->
                                        <div class="col-lg-6" v-if="!manualLoading && manual">
                                            <div class="nk-block-head">
                                                <div
                                                    class="nk-block-head-content"
                                                >
                                                    <h5
                                                        class="nk-block-title title"
                                                    >
                                                        Billing manual
                                                    </h5>
                                                    <p>
                                                        All informations from
                                                        the Billing manual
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
                                                                Event ID
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                {{
                                                                    manual.event_id
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Event
                                                                description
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
                                                                Rate
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                                :class="{
                                                                    'badge bg-danger text-white':
                                                                        invoice.rate !==
                                                                        (manual
                                                                            .event_detail
                                                                            ?.rates?.[0]
                                                                            ?.rate ??
                                                                            'N/A'),
                                                                }"
                                                            >
                                                                {{
                                                                    manual
                                                                        .event_detail
                                                                        .rates &&
                                                                    manual
                                                                        .event_detail
                                                                        .rates
                                                                        .length >
                                                                        0
                                                                        ? manual
                                                                              .event_detail
                                                                              .rates[0]
                                                                              .rate
                                                                        : "N/A"
                                                                }}
                                                            </div>
                                                        </div>
                                                    </li>
                                                </ul>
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
                                                                Status
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                <span
                                                                    class="badge badge-dim badge-sm"
                                                                    :class="{
                                                                        'bg-outline-warning':
                                                                            invoice.status ===
                                                                            'pending',
                                                                        'bg-outline-success':
                                                                            invoice.status ===
                                                                            'completed',
                                                                    }"
                                                                >
                                                                    {{
                                                                        invoice.status
                                                                    }}
                                                                </span>
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <!--<li class="data-item">
                                                        <div class="data-col">
                                                            <div
                                                                class="data-label"
                                                            >
                                                                Mismatch reason
                                                            </div>
                                                            <div
                                                                class="data-value"
                                                            >
                                                                <span
                                                                    class="badge badge-dim badge-sm"
                                                                >
                                                                </span>
                                                            </div>
                                                        </div>
                                                    </li>-->
                                                </ul>
                                            </div>
                                            <!-- .card -->
                                        </div>
                                        <!-- Si le manual est null ou non trouvé -->
                                        <div
                                            v-else-if="!manualLoading"
                                            class="alert alert-warning alert-icon"
                                        >
                                            <em
                                                class="icon ni ni-alert-circle"
                                            ></em>
                                            This event_id :
                                            <strong>{{
                                                invoice.event_id
                                            }}</strong>
                                            doesn't exist in the Billing Manual
                                        </div>
                                        <!-- .col -->
                                        <!--Alert-->
                                        <div
                                            v-if="successMessage"
                                            class="alert alert-pro alert-success"
                                        >
                                            <div class="alert-text">
                                                <h6>Success</h6>
                                                <p>{{ successMessage }}</p>
                                            </div>
                                        </div>
                                        <div
                                            class="col-lg-6"
                                            v-if="invoice.status === 'pending'"
                                        >
                                            <div class="nk-block-head">
                                                <div
                                                    class="nk-block-head-content"
                                                >
                                                    <h5
                                                        class="nk-block-title title"
                                                    >
                                                        Verify by schemes
                                                    </h5>
                                                    <p></p>
                                                </div>
                                            </div>
                                            <div class="card">
                                                <div class="card-inner">
                                                    <div
                                                        v-if="errorMessage"
                                                        class="alert alert-danger alert-icon alert-primary"
                                                    >
                                                        <em
                                                            class="icon ni ni-alert-circle"
                                                        ></em>
                                                        <p>
                                                            {{ errorMessage }}
                                                        </p>
                                                    </div>
                                                    <form
                                                        @submit.prevent="
                                                            resolveReview
                                                        "
                                                        class="form-validate is-alter"
                                                    >
                                                        <div class="row g-gs">
                                                            <div
                                                                class="col-md-12"
                                                            >
                                                                <div
                                                                    class="form-group"
                                                                >
                                                                    <label
                                                                        class="form-label"
                                                                        for="fva-message"
                                                                        >Reason</label
                                                                    >
                                                                    <div
                                                                        class="form-control-wrap"
                                                                    >
                                                                        <textarea
                                                                            v-model="
                                                                                verificationReason
                                                                            "
                                                                            class="form-control form-control-sm"
                                                                            id="fva-message"
                                                                            name="fva-message"
                                                                            placeholder="Write your message"
                                                                        ></textarea>
                                                                    </div>
                                                                </div>
                                                            </div>

                                                            <div
                                                                class="col-md-12"
                                                            >
                                                                <div
                                                                    class="form-group"
                                                                >
                                                                    <button
                                                                        type="submit"
                                                                        class="btn btn-lg btn-primary"
                                                                        :disabled="
                                                                            resolving
                                                                        "
                                                                    >
                                                                        {{
                                                                            resolving
                                                                                ? "Validating..."
                                                                                : "Verified"
                                                                        }}
                                                                    </button>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </form>
                                                </div>
                                            </div>
                                        </div>
                                        <div
                                            v-if="
                                                reviewInfo &&
                                                reviewInfo.status ===
                                                    'completed' &&
                                                reviewInfo.reason
                                            "
                                            class="alert alert-pro alert-primary"
                                        >
                                            <p>
                                                <strong>🗓️ Resolved at:</strong>
                                                {{
                                                    new Date(
                                                        reviewInfo.resolved_at,
                                                    ).toLocaleString()
                                                }}
                                            </p>
                                            <p>
                                                <strong>👤 Resolved by:</strong>
                                                {{
                                                    reviewInfo.resolved_by ||
                                                    "N/A"
                                                }}
                                            </p>
                                            <p>
                                                <strong>📝 Reason:</strong>
                                                {{ reviewInfo.reason }}
                                            </p>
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
import { ref, onMounted, onErrorCaptured } from "vue";
import { useRoute } from "vue-router";
import { BillingManualService } from "../../shared/service/BillingManualService";
import { InvoiceService } from "../../shared/service/InvoiceService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

const loading = ref(true);
const error = ref<string | null>(null);

const route = useRoute();
const eventId = route.params.event_id as string;
const invoiceId = route.params.invoice_id as string;
const countryCode = route.params.country_code as string;
const clientName = route.params.client as string;

console.log("params:", { eventId, invoiceId, countryCode, clientName });

// Billing Manual
const { getBillingManualByEventId } = BillingManualService();
const manual = ref<any>(null);
const manualLoading = ref(false);

const loadBillingManual = async () => {
  manualLoading.value = true;
  try {
    let eventIdToUse = eventId;
    if (eventIdToUse?.startsWith("T")) {
      eventIdToUse = "2" + eventIdToUse.substring(1);
    }
    const res = await getBillingManualByEventId(eventIdToUse, countryCode);
    const payload = (res as any)?.data ?? res;
    manual.value = payload?.items?.[0] ?? (Array.isArray(payload) ? payload[0] : payload ?? null);
  } catch (e) {
    manual.value = null;
  } finally {
    manualLoading.value = false;
  }
};

// Invoice
const { getInvoicesByClient, resolveReviewQueue, getReviewByInvoiceLineId } = InvoiceService();

const invoice = ref<any>(null);

const loadInvoice = async () => {
  loading.value = true;
  error.value = null;
  try {
    const results = await getInvoicesByClient(clientName, {
      id: Number(invoiceId), 
    });

    const list = Array.isArray(results) ? results : (results?.items ?? []);
    invoice.value = list?.[0] ?? null;

    if (!invoice.value) {
      error.value = `Aucune facture trouvée pour client=${clientName}, id=${invoiceId}.`;
    }
  } catch (err: any) {
    console.error("getInvoicesByClient failed:", err);
    error.value =
      err?.response?.data?.detail ||
      err?.response?.data?.message ||
      err?.message ||
      "Erreur inattendue";
  } finally {
    loading.value = false;
  }
};

// Review queue
const verificationReason = ref("");
const resolving = ref(false);
const successMessage = ref("");
const errorMessage = ref("");

const resolveReview = async () => {
  successMessage.value = "";
  errorMessage.value = "";

  if (!verificationReason.value.trim()) {
    errorMessage.value = "Reason is required before validation.";
    return;
  }
  if (!invoice.value?.invoice_id) return;

  try {
    resolving.value = true;
    await resolveReviewQueue(Number(invoice.value.invoice_id), verificationReason.value);
    invoice.value = { ...invoice.value, status: "completed" };
    successMessage.value = "Review has been successfully resolved.";
  } catch (err) {
    console.error("Erreur lors de la validation :", err);
    errorMessage.value = "An unexpected error occurred during review resolution.";
  } finally {
    resolving.value = false;
  }
};

// List of review queue
const reviewInfo = ref<any>(null);

const loadReviewInfo = async () => {
  if (!invoice.value?.invoice_id) return;
  try {
    reviewInfo.value = await getReviewByInvoiceLineId(Number(invoice.value.invoice_id));
  } catch (err: any) {
    if (err?.response?.status === 404) {
      console.warn("No review info found for this invoice line.");
      reviewInfo.value = [];
      return;
    }
    console.warn("Review fetch error:", err);
  }
};

// Safety: capter une erreur de rendu pour éviter l'écran blanc
onErrorCaptured((err) => {
  console.error("Component error:", err);
  error.value = (err as Error).message ?? "Unexpected error";
  loading.value = false;
  return false;
});

onMounted(async () => {
  loading.value = true;
  try {
    await Promise.all([loadBillingManual(), loadInvoice()]);
    if (invoice.value?.invoice_id) await loadReviewInfo();
  } finally {
    loading.value = false;
  }
});
</script>

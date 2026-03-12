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
                            <div class="nk-block">
                                <div class="card">
                                    <div class="card-aside-wrap">
                                        <div class="card-inner card-inner-lg">
                                            <div
                                                class="nk-block-head nk-block-head-lg"
                                            >
                                                <div class="nk-block-between">
                                                    <div
                                                        class="nk-block-head-content"
                                                    >
                                                        <h4
                                                            class="nk-block-title"
                                                        >
                                                            Security Settings
                                                        </h4>
                                                        <div
                                                            class="nk-block-des"
                                                        >
                                                            <p>
                                                                These settings
                                                                are helps you
                                                                keep your
                                                                account secure.
                                                            </p>
                                                        </div>
                                                    </div>
                                                    <div
                                                        class="nk-block-head-content align-self-start d-lg-none"
                                                    >
                                                        <a
                                                            href="#"
                                                            class="toggle btn btn-icon btn-trigger mt-n1"
                                                            data-target="userAside"
                                                            ><em
                                                                class="icon ni ni-menu-alt-r"
                                                            ></em
                                                        ></a>
                                                    </div>
                                                </div>
                                            </div>
                                            <!-- .nk-block-head -->
                                            <div class="nk-block">
                                                <div class="card">
                                                    <div
                                                        class="card-inner-group"
                                                    >
                                                        <!--
                                                        <div class="card-inner">
                                                            <div
                                                                class="between-center flex-wrap flex-md-nowrap g-3"
                                                            >
                                                                <div
                                                                    class="nk-block-text"
                                                                >
                                                                    <h6>
                                                                        Save my
                                                                        Activity
                                                                        Logs
                                                                    </h6>
                                                                    <p>
                                                                        You can
                                                                        save
                                                                        your all
                                                                        activity
                                                                        logs
                                                                        including
                                                                        unusual
                                                                        activity
                                                                        detected.
                                                                    </p>
                                                                </div>
                                                                <div
                                                                    class="nk-block-actions"
                                                                >
                                                                    <ul
                                                                        class="align-center gx-3"
                                                                    >
                                                                        <li
                                                                            class="order-md-last"
                                                                        >
                                                                            <div
                                                                                class="custom-control custom-switch me-n2"
                                                                            >
                                                                                <input
                                                                                    type="checkbox"
                                                                                    class="custom-control-input"
                                                                                    checked=""
                                                                                    id="activity-log"
                                                                                />
                                                                                <label
                                                                                    class="custom-control-label"
                                                                                    for="activity-log"
                                                                                ></label>
                                                                            </div>
                                                                        </li>
                                                                    </ul>
                                                                </div>
                                                            </div>
                                                        </div>
                                                        -->
                                                        <!-- .card-inner -->
                                                        <div class="card-inner">
                                                            <div
                                                                class="between-center flex-wrap g-3"
                                                            >
                                                                <div
                                                                    class="nk-block-text"
                                                                >
                                                                    <h6>
                                                                        Change
                                                                        Password
                                                                    </h6>
                                                                    <p>
                                                                        Set a
                                                                        unique
                                                                        password
                                                                        to
                                                                        protect
                                                                        your
                                                                        account.
                                                                    </p>
                                                                </div>
                                                                <div
                                                                    class="nk-block-actions flex-shrink-sm-0"
                                                                >
                                                                    <ul
                                                                        class="align-center flex-wrap flex-sm-nowrap gx-3 gy-2"
                                                                    >
                                                                        <li
                                                                            class="order-md-last"
                                                                        >
                                                                            <a
                                                                                href="#"
                                                                                class="btn btn-primary"
                                                                                >Change
                                                                                Password</a
                                                                            >
                                                                        </li>
                                                                        <li>
                                                                            <em
                                                                                class="text-soft text-date fs-12px"
                                                                                >Last
                                                                                changed:
                                                                                <span
                                                                                    >Aug 18, 2025</span
                                                                                ></em
                                                                            >
                                                                        </li>
                                                                    </ul>
                                                                </div>
                                                            </div>
                                                        </div>
                                                        <!-- .card-inner -->
                                                        <!--
                                                        <div class="card-inner">
                                                            <div
                                                                class="between-center flex-wrap flex-md-nowrap g-3"
                                                            >
                                                                <div
                                                                    class="nk-block-text"
                                                                >
                                                                    <h6>
                                                                        2 Factor
                                                                        Auth
                                                                        &nbsp;
                                                                        <span
                                                                            class="badge badge-success ms-0"
                                                                            >Enabled</span
                                                                        >
                                                                    </h6>
                                                                    <p>
                                                                        Secure
                                                                        your
                                                                        account
                                                                        with 2FA
                                                                        security.
                                                                        When it
                                                                        is
                                                                        activated
                                                                        you will
                                                                        need to
                                                                        enter
                                                                        not only
                                                                        your
                                                                        password,
                                                                        but also
                                                                        a
                                                                        special
                                                                        code
                                                                        using
                                                                        app. You
                                                                        can
                                                                        receive
                                                                        this
                                                                        code by
                                                                        in
                                                                        mobile
                                                                        app.
                                                                    </p>
                                                                </div>
                                                                <div
                                                                    class="nk-block-actions"
                                                                >
                                                                    <a
                                                                        href="#"
                                                                        class="btn btn-primary"
                                                                        >Disable</a
                                                                    >
                                                                </div>
                                                            </div>
                                                        </div>
                                                        -->
                                                        <!-- .card-inner -->
                                                    </div>
                                                    <!-- .card-inner-group -->
                                                </div>
                                                <!-- .card -->
                                            </div>
                                            <!-- .nk-block -->
                                        </div>
                                        <!-- .card-inner -->
                                        <div
                                            class="card-aside card-aside-left user-aside toggle-slide toggle-slide-left toggle-break-lg"
                                            data-toggle-body="true"
                                            data-content="userAside"
                                            data-toggle-screen="lg"
                                            data-toggle-overlay="true"
                                        >
                                            <div class="card-inner-group">
                                                <div class="card-inner">
                                                    <div class="user-card">
                                                        <div
                                                            class="user-avatar bg-primary"
                                                        >
                                                            <span>AB</span>
                                                        </div>
                                                        <div class="user-info">
                                                            <span
                                                                class="lead-text"
                                                                >Dylan Chinnasamy</span
                                                            >
                                                            <span
                                                                class="sub-text"
                                                                >dylan.chinnasamy@cfs-africa.com</span
                                                            >
                                                        </div>
                                                    </div>
                                                </div>
                                                <div class="card-inner p-0">
                                                    <ul class="link-list-menu">
                                                        <li>
                                                            <router-link
                                                                to="/account/profile"
                                                            >
                                                                <em
                                                                    class="icon ni ni-user-fill-c"
                                                                ></em
                                                                ><span
                                                                    >Personal
                                                                    Infomation</span
                                                                ></router-link
                                                            >
                                                        </li>
                                                        <li>
                                                            <router-link
                                                                to="/account/logs"
                                                            >
                                                                <em
                                                                    class="icon ni ni-activity-round-fill"
                                                                ></em
                                                                ><span
                                                                    >Account
                                                                    Activity</span
                                                                ></router-link
                                                            >
                                                        </li>
                                                        <li>
                                                            <router-link
                                                                class="active"
                                                                to="/account/settings"
                                                            >
                                                                <em
                                                                    class="icon ni ni-lock-alt-fill"
                                                                ></em
                                                                ><span
                                                                    >Security
                                                                    Settings</span
                                                                ></router-link
                                                            >
                                                        </li>
                                                    </ul>
                                                </div>
                                                <!-- .card-inner -->
                                            </div>
                                            <!-- .card-inner-group -->
                                        </div>
                                        <!-- .card-aside -->
                                    </div>
                                    <!-- .card-aside-wrap -->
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
</template>
<script setup lang="ts">
import { ref, onMounted, computed } from "vue";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

onMounted(async () => {
    // ...
});
</script>

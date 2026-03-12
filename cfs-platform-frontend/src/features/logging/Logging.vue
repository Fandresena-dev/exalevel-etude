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
                                            Audit Logging
                                        </h3>
                                        <div class="nk-block-des">
                                            <p>
                                                Here is your last recent
                                                activities log.
                                            </p>
                                        </div>
                                    </div>
                                    <div class="nk-block-head-content">
                                        <a
                                            href="#"
                                            class="btn btn-outline-light bg-white d-none d-sm-inline-flex"
                                            ><em
                                                class="icon ni ni-download-cloud"
                                            ></em
                                            ><span>Export</span></a
                                        >
                                        <a
                                            href="#"
                                            class="btn btn-icon btn-outline-light bg-white d-inline-flex d-sm-none"
                                            ><em
                                                class="icon ni ni-download-cloud"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                            </div>
                            <!-- .nk-block-head -->
                            <div class="nk-block">
                                <div class="tab-pane" id="activity">
                                    <div class="nk-block-head nk-block-head-lg">
                                        <div class="nk-block-between">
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
                                    <div class="nk-block card">
                                        <table class="table table-ulogs">
                                            <thead class="table-light">
                                                <tr>
                                                    <th class="tb-col-ip">
                                                        <span
                                                            class="overline-title"
                                                            >Timestamp
                                                            <span
                                                                class="d-sm-none"
                                                                >/ IP</span
                                                            ></span
                                                        >
                                                    </th>
                                                    <th class="tb-col-ip">
                                                        <span
                                                            class="overline-title"
                                                            >User</span
                                                        >
                                                    </th>
                                                    <th class="tb-col-ip">
                                                        <span
                                                            class="overline-title"
                                                            >Action</span
                                                        >
                                                    </th>
                                                    <th class="tb-col-time">
                                                        <span
                                                            class="overline-title"
                                                            >Detail</span
                                                        >
                                                    </th>
                                                    <!--<th class="tb-col-action"><span class="overline-title">Details</span></th>-->
                                                </tr>
                                            </thead>
                                            <tbody>
                                                <template
                                                    v-for="log in logs"
                                                    :key="log.id"
                                                >
                                                    <tr>
                                                        <td class="tb-col-ip">
                                                            {{
                                                                log.message
                                                                    .timestamp
                                                            }}
                                                        </td>
                                                        <td class="tb-col-ip">
                                                            <span
                                                                class="sub-text"
                                                                >{{
                                                                    log.message
                                                                        .user_name
                                                                }}</span
                                                            >
                                                        </td>
                                                        <td class="tb-col-ip">
                                                            <span
                                                                class="sub-text"
                                                                >{{
                                                                    log.message
                                                                        .action
                                                                }}</span
                                                            >
                                                        </td>
                                                        <td class="tb-col-time">
                                                            <span
                                                                class="sub-text"
                                                                >{{
                                                                    log.message
                                                                        .detail
                                                                }}</span
                                                            >
                                                        </td>
                                                        <!--<td class="tb-col-action">Billing_manual.pdf</td>-->
                                                    </tr>
                                                </template>
                                            </tbody>
                                        </table>
                                    </div>
                                    <!-- .nk-block-head -->
                                </div>
                                <!-- .tab-pane -->
                                <!-- .card -->
                            </div>
                            <!-- .nk-block -->
                        </div>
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
</template>

<script setup lang="ts">
    import { ref, onMounted, computed } from "vue";
    import { LogService } from "../../shared/service/LogService";
    import MainMenu from "../../shared/components/MainMenu.vue";
    import UserMenu from "../../shared/components/UserMenu.vue";

    const logs = ref([]);
    const isExporting = ref(false);
    const isLoading = ref(false);
    const currentPage = ref(1);
    const totalItems = ref(0);
    const pageSize = 10;
    const totalPages = computed(() => Math.ceil(totalItems.value / pageSize));

    const { getLogs } = LogService();

    const loadLogs = async () => {
        logs.value = await getLogs();
    };

    onMounted(async () => {
        await loadLogs();
    });


    const exportCsv = async (variant: ExportVariant) => {
    try {
        isExporting.value = true;
        // await downloadBillingCsv(variant, countryCode);
    } finally {
        isExporting.value = false;
    }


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
};
</script>

<style scoped></style>

<template>
    <!-- .nk-sidebar-element -->
    <div class="nk-sidebar-element">
        <div class="nk-sidebar-content">
            <div class="nk-sidebar-menu" data-simplebar>
                <ul class="nk-menu">
                    <!-- .nk-menu-item -->
                    <li class="nk-menu-heading">
                        <h6 class="overline-title text-primary-alt">
                            Dashboard
                        </h6>
                    </li>
                    <!-- .nk-menu-item -->
                    <li class="nk-menu-item">
                        <a href="/dashboard" class="nk-menu-link">
                            <span class="nk-menu-icon"
                                ><em class="icon ni ni-presentation"></em
                            ></span>
                            <span class="nk-menu-text">Dashboard</span>
                        </a>
                    </li>
                    <!-- .nk-menu-item -->
                    <li class="nk-menu-heading">
                        <h6 class="overline-title text-primary-alt">
                            Management
                        </h6>
                    </li>
                    <!-- .nk-menu-item -->
                    <li class="nk-menu-item">
                        <router-link to="/users" class="nk-menu-link">
                            <span class="nk-menu-icon"
                                ><em class="icon ni ni-users"></em
                            ></span>
                            <span class="nk-menu-text"
                                >Users & Access Control</span
                            >
                        </router-link>
                    </li>
                    <li
                        class="nk-menu-item"
                        :style="{
                            display: isSuperAdmin ? 'block' : 'none',
                        }"
                    >
                        <router-link to="/clients" class="nk-menu-link">
                            <span class="nk-menu-icon"
                                ><em class="icon ni ni-layers"></em
                            ></span>
                            <span class="nk-menu-text">Companies</span>
                        </router-link>
                    </li>
                    <!--menu-item -->
                    <li class="nk-menu-heading">
                        <h6 class="overline-title text-primary-alt">
                            Billing Invoices
                        </h6>
                    </li>
                    <!-- .nk-menu-item -->
                    <li
                        class="nk-menu-item has-sub"
                        :class="{ 'active current-page': isMastercardOpen }"
                    >
                        <a
                            href="#"
                            class="nk-menu-link nk-menu-toggle"
                            @click.prevent="
                                isMastercardOpen = !isMastercardOpen
                            "
                        >
                            <span class="nk-menu-icon">
                                <em class="icon ni ni-cc-alt2"></em>
                            </span>
                            <span class="nk-menu-text">Mastercard</span>
                        </a>
                        <ul
                            class="nk-menu-sub"
                            :style="{
                                display: isMastercardOpen ? 'block' : 'none',
                            }"
                        >
                            <li
                                class="nk-menu-item"
                                :class="{
                                    'active current-page':
                                        route.path.startsWith(
                                            '/billing-manuals/mastercard',
                                        ),
                                }"
                                :style="{
                                    display: isSuperAdmin ? 'block' : 'none',
                                }"
                            >
                                <router-link
                                    to="/billing-manuals/mastercard"
                                    class="nk-menu-link"
                                >
                                    <span class="nk-menu-text"
                                        >Billing Manual</span
                                    >
                                </router-link>
                            </li>
                            <li
                                class="nk-menu-item"
                                :class="{
                                    'active current-page':
                                        route.path.startsWith(
                                            '/billing-invoices/mastercard',
                                        ),
                                }"
                            >
                                <router-link
                                    to="/billing-invoices/mastercard"
                                    class="nk-menu-link"
                                >
                                    <span class="nk-menu-text">Invoices</span>
                                </router-link>
                            </li>
                        </ul>
                        <!-- .nk-menu-sub -->
                    </li>
                    <li
                      class="nk-menu-item has-sub"
                      :class="{ 'active current-page': isVisadOpen }"
                  >
                    <a
                        href="#"
                        class="nk-menu-link nk-menu-toggle"
                        @click.prevent="
                                isVisadOpen = !isVisadOpen
                            "
                    >
                            <span class="nk-menu-icon">
                                <em class="icon ni ni-cc-alt2"></em>
                            </span>
                      <span class="nk-menu-text">Visa</span>
                    </a>
                    <ul
                        class="nk-menu-sub"
                        :style="{
                                display: isVisadOpen ? 'block' : 'none',
                            }"
                    >
                      <li
                          class="nk-menu-item"
                          :class="{
                                    'active current-page':
                                        route.path.startsWith(
                                            '/billing-manuals/visa',
                                        ),
                                }"
                          :style="{
                                    display: isSuperAdmin ? 'block' : 'none',
                                }"
                      >
                        <router-link
                            to="/billing-manuals/visa"
                            class="nk-menu-link"
                        >
                                    <span class="nk-menu-text"
                                    >Billing Manual</span
                                    >
                        </router-link>
                      </li>
                      <li
                          class="nk-menu-item"
                          :class="{
                                    'active current-page':
                                        route.path.startsWith(
                                            '/billing-invoices/visa',
                                        ),
                                }"
                      >
                        <router-link
                            to="/billing-invoices/visa"
                            class="nk-menu-link"
                        >
                          <span class="nk-menu-text">Invoices</span>
                        </router-link>
                      </li>
                    </ul>
                    <!-- .nk-menu-sub -->
                  </li>
                    <!-- .nk-menu-item -->
                    <!--menu-item -->
                    <li class="nk-menu-heading">
                        <h6 class="overline-title text-primary-alt">
                            Applications
                        </h6>
                    </li>
                    <li class="nk-menu-item">
                        <router-link to="/files" class="nk-menu-link">
                            <span class="nk-menu-icon"
                                ><em class="icon ni ni-files"></em
                            ></span>
                            <span class="nk-menu-text">File Manager</span>
                        </router-link>
                    </li>

                    <li class="nk-menu-heading">
                        <h6 class="overline-title text-primary-alt">
                            Audit trails & Logging
                        </h6>
                    </li>
                    <!-- .nk-menu-item -->
                    <li class="nk-menu-item">
                        <router-link to="/logs" class="nk-menu-link">
                            <span class="nk-menu-icon"
                                ><em class="icon ni ni-view-col"></em
                            ></span>
                            <span class="nk-menu-text">Loggings</span>
                        </router-link>
                    </li>
                </ul>
                <!-- .nk-menu -->
            </div>
            <!-- .nk-sidebar-menu -->
        </div>
        <!-- .nk-sidebar-content -->
    </div>
    <!-- .nk-sidebar-element -->
</template>
<script setup lang="ts">
import { ref, watch, onMounted } from "vue";
import { useRoute } from "vue-router";
import { useAuthStore } from "../store/Auth";
const route = useRoute();
const isMastercardOpen = ref(false);
const isVisadOpen = ref(false);
const isSuperAdmin = ref(false);

const auth = useAuthStore();

// Ouvre automatiquement le menu si on est sur une page Mastercard
watch(
    () => route.path,
    (path) => {
        isMastercardOpen.value = path.startsWith("/billing-manuals/mastercard") || path.startsWith("/billing-invoices/mastercard");
        isVisadOpen.value = path.startsWith("/billing-manuals/visa") || path.startsWith("/billing-invoices/visa");
    },
    { immediate: true },
);

onMounted(async () => {
    auth.loadUserFromToken();
    isSuperAdmin.value = auth.user?.type === "SUPERUSER";
});
</script>

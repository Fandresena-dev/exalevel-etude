<template>
    <div class="nk-header-tools">
        <ul class="nk-quick-nav">
            <!-- .dropdown -->
            <li class="dropdown user-dropdown">
                <a href="#" class="dropdown-toggle" data-bs-toggle="dropdown">
                    <div class="user-toggle">
                        <div class="user-avatar sm">
                            <em class="icon ni ni-user-alt"></em>
                        </div>
                    </div>
                </a>
                <div class="dropdown-menu dropdown-menu-md dropdown-menu-end">
                    <div
                        class="dropdown-inner user-card-wrap bg-lighter d-none d-md-block"
                    >
                        <div class="user-card">
                            <div class="user-avatar">
                                <span>AB</span>
                            </div>
                            <div class="user-info">
                                <span class="lead-text">
                                    {{ auth.user?.firstname
                                    }}{{ auth.user?.lastname }}</span
                                >
                                <span class="sub-text">
                                    {{ auth.user?.email }}
                                </span>
                            </div>
                        </div>
                    </div>
                    <div class="dropdown-inner">
                        <ul class="link-list">
                            <li>
                                <router-link to="/account/profile"
                                    ><em class="icon ni ni-user-alt"></em
                                    ><span>View Profile</span>
                                </router-link>
                            </li>
                            <li>
                                <router-link to="/account/settings">
                                    <em class="icon ni ni-setting-alt"></em
                                    ><span>Account Setting</span></router-link
                                >
                            </li>
                            <li>
                                <router-link to="/account/logs">
                                    <em class="icon ni ni-activity-alt"></em
                                    ><span>Login Activity</span>
                                </router-link>
                            </li>
                        </ul>
                    </div>
                    <div class="dropdown-inner">
                        <ul class="link-list">
                            <li>
                                <a href="/signin"
                                    ><em class="icon ni ni-signout"></em
                                    ><span>Sign out</span></a
                                >
                            </li>
                        </ul>
                    </div>
                </div>
            </li>
        </ul>
    </div>
</template>
<script setup lang="ts">
import { onMounted } from "vue";
import { useAuthStore } from "../../shared/store/Auth";
const auth = useAuthStore();

onMounted(async () => {
    auth.loadUserFromToken();
});
</script>

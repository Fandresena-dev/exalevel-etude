<template>
    <div class="nk-app-root">
        <!-- main @s -->
        <div class="nk-main">
            <!-- wrap @s -->
            <div class="nk-wrap nk-wrap-nosidebar">
                <!-- content @s -->
                <div class="nk-content">
                    <div class="nk-block nk-block-middle nk-auth-body wide-xs">
                        <div class="brand-logo pb-4 text-center">
                            <a href="/dashboard" class="logo-link">
                                <img
                                    class="logo-light logo-img logo-img-lg"
                                    src="/images/logo.png"
                                    srcset="/images/logo2x.png 2x"
                                    alt="logo"
                                />
                                <img
                                    class="logo-dark logo-img logo-img-lg"
                                    src="/images/logo-dark.png"
                                    srcset="/images/logo-dark2x.png 2x"
                                    alt="logo-dark"
                                />
                            </a>
                        </div>
                        <div class="card">
                            <div class="card-inner card-inner-lg">
                                <div class="nk-block-head">
                                    <div class="nk-block-head-content">
                                        <h4 class="nk-block-title">
                                            Set the superuser password
                                        </h4>
                                        <div class="nk-block-des">
                                            <p>
                                                The password should contains at
                                                least 8 characters and special
                                                characters
                                            </p>
                                        </div>
                                    </div>
                                </div>
                                <form @submit.prevent="handleSubmit">
                                    <div class="form-group">
                                        <div class="form-label-group">
                                            <label
                                                class="form-label"
                                                for="password"
                                                >Password</label
                                            >
                                        </div>
                                        <div class="form-control-wrap">
                                            <a
                                                href="#"
                                                class="form-icon form-icon-right passcode-switch lg"
                                                data-target="password"
                                            >
                                                <em
                                                    class="passcode-icon icon-show icon ni ni-eye"
                                                ></em>
                                                <em
                                                    class="passcode-icon icon-hide icon ni ni-eye-off"
                                                ></em>
                                            </a>
                                            <input
                                                type="password"
                                                class="form-control form-control-lg"
                                                id="password"
                                                placeholder="Enter a new password"
                                                v-model="form.passwd"
                                            />
                                        </div>
                                    </div>
                                    <div class="form-group">
                                        <div class="form-label-group">
                                            <label
                                                class="form-label"
                                                for="confirm-password"
                                                >Password confirmation</label
                                            >
                                        </div>
                                        <div class="form-control-wrap">
                                            <a
                                                href="#"
                                                class="form-icon form-icon-right passcode-switch lg"
                                                data-target="confirm-password"
                                            >
                                                <em
                                                    class="passcode-icon icon-show icon ni ni-eye"
                                                ></em>
                                                <em
                                                    class="passcode-icon icon-hide icon ni ni-eye-off"
                                                ></em>
                                            </a>
                                            <input
                                                type="password"
                                                class="form-control form-control-lg"
                                                id="confirm-password"
                                                v-model="form.confirm_passwd"
                                                placeholder="Confirm the password"
                                            />
                                        </div>
                                    </div>
                                    <div class="form-group">
                                        <button
                                            class="btn btn-lg btn-primary btn-block"
                                        >
                                            Save Password
                                        </button>
                                    </div>
                                </form>
                                <!--<div class="form-note-s2 text-center pt-4"> New on our platform? <a href="html/pages/auths/auth-register-v2.html">Create an account</a>-->
                            </div>
                        </div>
                    </div>
                </div>
                <div class="nk-footer nk-auth-footer-full">
                    <div class="container wide-lg">
                        <div class="row g-3">
                            <div class="col-lg-6 order-lg-last">
                                <ul
                                    class="nav nav-sm justify-content-center justify-content-lg-end"
                                >
                                    <!--
                                    <li class="nav-item">
                                        <a class="link link-primary fw-normal py-2 px-3" href="#">Terms & Condition</a>
                                    </li>
                                    <li class="nav-item">
                                        <a class="link link-primary fw-normal py-2 px-3" href="#">Privacy Policy</a>
                                    </li>
                                    <li class="nav-item">
                                        <a class="link link-primary fw-normal py-2 px-3" href="#">Help</a>
                                    </li>
                                    -->
                                    <li class="nav-item dropup">
                                        <a
                                            class="dropdown-toggle dropdown-indicator has-indicator link link-primary fw-normal py-2 px-3"
                                            data-bs-toggle="dropdown"
                                            data-offset="0,10"
                                            ><span>English</span></a
                                        >
                                        <div
                                            class="dropdown-menu dropdown-menu-sm dropdown-menu-end"
                                        >
                                            <ul class="language-list">
                                                <li>
                                                    <a
                                                        href="#"
                                                        class="language-item"
                                                    >
                                                        <img
                                                            src="/images/flags/english.png"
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
                                </ul>
                            </div>
                            <div class="col-lg-6">
                                <div
                                    class="nk-block-content text-center text-lg-left"
                                >
                                    <p class="text-soft">
                                        &copy; 2026 CFS Africa. All Rights
                                        Reserved.
                                    </p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <!-- wrap @e -->
        </div>
        <!-- content @e -->
    </div>
    <!-- main @e -->
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import { UserService } from "../../shared/service/UserService";

const route = useRoute();
const router = useRouter();
const token = ref<string | null>(null);
const { setSuPasswd } = UserService();

const form = ref({
    passwd: "",
    confirm_passwd: "",
});

const isPasswdValid = computed(() => {
    const pw = form.value.passwd;
    return (
        pw.length >= 8 &&
        /[A-Z]/.test(pw) && // has uppercase
        /[^A-Za-z0-9]/.test(pw) // has special character
    );
});

const isPasswdsMatch = computed(() => {
    return form.value.passwd === form.value.confirm_passwd;
});

const isFormValid = computed(() => {
    return isPasswdValid.value && isPasswdsMatch.value;
});

onMounted(() => {
    token.value = (route.query.token as string) || null;
});

const handleSubmit = async () => {
    try {
        if (isPasswdsMatch.value && isFormValid.value) {
            const response = await setSuPasswd(form.value);
            router.push("/signin");
        } else {
            alert(
                "Password should be at least 8 characters long, contains at least one uppercase letter, and one special character",
            );
        }
    } catch (err) {
        console.error("Failed to submit form:", err);
    }
};
</script>

<style scoped></style>

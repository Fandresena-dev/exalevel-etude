<template>
    <div class="nk-file-item nk-file">
        <div class="nk-file-info">
            <div class="nk-file-title">
                <div class="custom-control custom-control-sm custom-checkbox notext">
                    <input type="checkbox" class="custom-control-input" id="file-check-n1">
                    <label class="custom-control-label" for="file-check-n1"></label>
                </div>
                <div class="nk-file-icon">
                    <router-link
                        class="nk-file-icon-link"
                        :to="{
                            path: '/files',
                            query: { path: bucket.object_name },
                        }"
                    >
                        <span class="nk-file-icon-type">
                            <BucketIcon :bucket="bucket" />
                        </span>
                    </router-link>
                </div>
                <div class="nk-file-name">
                    <div class="nk-file-name-text">
                        <a href="#" class="title">{{ bucket.object_name }}</a>
                        <div class="nk-file-star asterisk"><a href="#"><em class="asterisk-off icon ni ni-star"></em><em class="asterisk-on icon ni ni-star-fill"></em></a></div>
                    </div>
                </div>
            </div>
        </div>
        <div class="nk-file-meta">
            <div class="tb-lead">Today, 08:29 AM</div>
        </div>
        <div class="nk-file-members">
            <div class="tb-lead">Only Me</div>
        </div>
        <div class="nk-file-actions">
            <div class="dropdown">
                <a href="" class="dropdown-toggle btn btn-sm btn-icon btn-trigger" data-bs-toggle="dropdown"><em class="icon ni ni-more-h"></em></a>
                <div class="dropdown-menu dropdown-menu-end">
                    <ul class="link-list-plain no-bdr">
                        <!--
                        <li><a href="#file-details" data-bs-toggle="modal"><em class="icon ni ni-eye"></em><span>Details</span></a></li>
                        <li><a href="#file-share" data-bs-toggle="modal"><em class="icon ni ni-share"></em><span>Share</span></a></li>
                        <li><a href="#file-copy" data-bs-toggle="modal"><em class="icon ni ni-copy"></em><span>Copy</span></a></li>
                        <li><a href="#file-move" data-bs-toggle="modal"><em class="icon ni ni-forward-arrow"></em><span>Move</span></a></li>
                        -->
                        <li><a href="#" class="file-dl-toast"><em class="icon ni ni-download"></em><span>Download</span></a></li>
                        <!--
                        <li><a href="#"><em class="icon ni ni-pen"></em><span>Rename</span></a></li>
                        <li><a href="#"><em class="icon ni ni-trash"></em><span>Delete</span></a></li>
                        -->
                    </ul>
                </div>
            </div>
        </div>
    </div><!-- .nk-file -->

</template>

<script setup>
import BucketIcon from "./BucketIcon.vue";
defineProps({
    bucket: Object,
});
</script>

<style scoped></style>

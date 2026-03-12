<template>
    <div class="nk-file-item nk-file">
        <div class="nk-file-info">
            <div class="nk-file-title">
                <div class="nk-file-icon">
                  <!-- Directory -->
                  <router-link
                    v-if="bucket.type === 'D'"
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

                  <!-- File -->
                  <span
                    v-else
                    class="nk-file-icon-link cursor-pointer"
                    @click="handleObjectFileDownload(bucket.id)"
                  >
                    <span class="nk-file-icon-type">
                      <BucketIcon :bucket="bucket" />
                    </span>
                  </span>
                </div>
                <div class="nk-file-name">
                    <div class="nk-file-name-text">
                        <div class="title">{{ bucket.object_name }}</div>
                        <div class="asterisk">
                            <a href="#"
                                ><em class="asterisk-off icon ni ni-star"></em
                                ><em
                                    class="asterisk-on icon ni ni-star-fill"
                                ></em
                            ></a>
                        </div>
                    </div>
                </div>
            </div>
            <ul class="nk-file-desc">
                <li class="date">Today</li>
                <!--<li class="size">4.5 MB</li>-->
                <li class="members">3 Members</li>
            </ul>
        </div>
        <div class="nk-file-actions">
            <div class="dropdown">
                <a
                    href=""
                    class="dropdown-toggle btn btn-sm btn-icon btn-trigger"
                    data-bs-toggle="dropdown"
                    ><em class="icon ni ni-more-h"></em
                ></a>
                <div class="dropdown-menu dropdown-menu-end">
                    <ul class="link-list-plain no-bdr">
                        <!--
                        <li>
                            <a href="#file-details" data-bs-toggle="modal"
                                ><em class="icon ni ni-eye"></em
                                ><span>Details</span></a
                            >
                        </li>
                        <li>
                            <a href="#file-share" data-bs-toggle="modal"
                                ><em class="icon ni ni-share"></em
                                ><span>Share</span></a
                            >
                        </li>
                        <li>
                            <a href="#file-copy" data-bs-toggle="modal"
                                ><em class="icon ni ni-copy"></em
                                ><span>Copy</span></a
                            >
                        </li>
                        <li>
                            <a href="#file-move" data-bs-toggle="modal"
                                ><em class="icon ni ni-forward-arrow"></em
                                ><span>Move</span></a
                            >
                        </li>
                        -->
                        <li>
                            <a href="javascript:void(0)" class="file-dl-toast" @click="handleObjectFileDownload(bucket.id)"
                                ><em class="icon ni ni-download"></em
                                ><span>Download</span></a
                            >
                        </li>
                        <!--
                        <li>
                            <a href="#"
                                ><em class="icon ni ni-pen"></em
                                ><span>Rename</span></a
                            >
                        </li>
                        <li>
                            <a href="#"
                                ><em class="icon ni ni-trash"></em
                                ><span>Delete</span></a
                            >
                            </li>-->
                    </ul>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { BucketService } from "../../../shared/service/BucketService";
import BucketIcon from "./BucketIcon.vue";
defineProps({
    bucket: Object,
});

const { downloadFile } = BucketService();

const handleObjectFileDownload = async (id) => {
    try {
        await downloadFile(id);
    } catch (err) {
        console.error("Failed to validate download:", err);
    }
};
</script>

<style scoped></style>

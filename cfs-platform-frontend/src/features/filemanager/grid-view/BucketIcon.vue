<template>
    <component :is="iconComponent" />
</template>

<script setup lang="ts">
import { computed } from "vue";

import BucketIconDocument from "./BucketIconDocument.vue";
import BucketIconSpreadsheet from "./BucketIconSpreadsheet.vue";
import BucketIconUnlockedFolder from "./BucketIconUnlockedFolder.vue";
import BucketIconZip from "./BucketIconZip.vue";
import BucketIconPhoto from "./BucketIconPhoto.vue";

const { bucket } = defineProps<{
    bucket: {
        bucket: {
            type: Object;
            required: true;
        };
    };
}>();

function getFileExtension(filename: string): string {
    const parts = filename.split(".");
    return parts.length > 1 ? parts.pop()!.toLowerCase() : "";
}

// Map extension to icon component
const extensionIconMap = {
    xls: BucketIconSpreadsheet,
    xlsx: BucketIconSpreadsheet,
    png: BucketIconPhoto,
    jpg: BucketIconPhoto,
    pdf: BucketIconDocument,
    doc: BucketIconDocument,
    docx: BucketIconDocument,
    zip: BucketIconZip,
    folder: BucketIconUnlockedFolder,
};

const iconComponent = computed(() => {
    if (bucket.type === "D") return BucketIconUnlockedFolder; //D as Directory
    const ext = getFileExtension(bucket.object_name?.toLowerCase());
    return extensionIconMap[ext] || BucketIconDocument;
});
</script>

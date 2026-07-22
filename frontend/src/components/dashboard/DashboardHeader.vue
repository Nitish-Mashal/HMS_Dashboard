<template>
    <header class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">

        <!-- Left -->
        <div>
            <h1 class="text-3xl sm:text-4xl font-bold text-slate-900">
                {{ userName }}
            </h1>

            <p class="mt-1 text-sm sm:text-base text-gray-500">
                Overview of key hospital performance metrics
            </p>
        </div>

        <!-- Right -->
        <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3 w-full lg:w-auto">

            <!-- Element Plus Date Range Picker -->
            <div class="w-full sm:w-[320px] lg:w-[360px]">
                <el-date-picker v-model="dateRange" type="daterange" range-separator="-" start-placeholder="Start Date"
                    end-placeholder="End Date" format="DD/MM/YYYY" value-format="YYYY-MM-DD" single-panel
                    class="w-full" />
            </div>

            <!-- Back Button -->
            <a href="/desk/healthcare">
                <button
                    class="flex items-center justify-center gap-2 bg-blue-100 hover:bg-blue-200 text-black rounded-xl px-6 py-2 shadow-sm transition w-full sm:w-auto text-sm">

                    <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5"
                        stroke="currentColor" class="w-5 h-5">
                        <path stroke-linecap="round" stroke-linejoin="round"
                            d="M6.75 15.75 3 12m0 0 3.75-3.75M3 12h18" />
                    </svg>

                    Back
                </button>
            </a>

        </div>

    </header>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { storeToRefs } from "pinia";
import { createResource } from "frappe-ui";
import { useDashboardStore } from "@/stores/dashboard";

const dashboardStore = useDashboardStore();
const { dateRange } = storeToRefs(dashboardStore);

const userName = ref("Admin");

const userResource = createResource({
    url: "hms_dashboard.api.dashboard.get_logged_in_user",

    auto: false,

    onSuccess(data) {
        userName.value = data?.first_name || "Admin";
    },

    onError(error) {
        console.error("Failed to load user:", error);
    }
});

onMounted(() => {
    userResource.fetch();
});
</script>

<style scoped>
:deep(.el-date-editor.el-input__wrapper),
:deep(.el-date-editor.el-range-editor) {
    width: 100%;
    border-radius: 12px;
}

/* Mobile */
@media (max-width: 640px) {
    :deep(.el-date-editor.el-range-editor) {
        width: 100%;
    }
}
</style>
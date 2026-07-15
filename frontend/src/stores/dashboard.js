import { defineStore } from "pinia";
import { ref } from "vue";

export const useDashboardStore = defineStore("dashboard", () => {

    // No date selected by default
    const dateRange = ref([]);

    return {
        dateRange
    };
});
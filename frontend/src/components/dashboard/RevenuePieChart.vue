<template>
    <div>
        <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">

            <div class="font-semibold text-sm">
                Revenue By Category
            </div>

            <apexchart type="pie" height="260" :options="options" :series="series" />
        </div>
    </div>
</template>

<script setup>
import { ref, watch } from "vue"
import { createResource } from "frappe-ui"
import { storeToRefs } from "pinia"
import { useDashboardStore } from "@/stores/dashboard"

const dashboardStore = useDashboardStore()
const { dateRange } = storeToRefs(dashboardStore)

const series = ref([])

const options = ref({
    labels: [],

    legend: {
        position: "right"
    },

    plotOptions: {
        pie: {
            donut: {
                size: "70%"
            }
        }
    },

    dataLabels: {
        enabled: true
    },

    tooltip: {
        y: {
            formatter: (value) => `₹${value.toLocaleString()}`
        }
    }
})

const revenueResource = createResource({
    url: "hms_dashboard.api.dashboard_revenue_by_category.get_revenue_by_category",
    auto: true,

    makeParams() {
        if (!dateRange.value || dateRange.value.length !== 2) {
            return {}
        }

        return {
            from_date: dateRange.value[0],
            to_date: dateRange.value[1]
        }
    },

    onSuccess(data) {
        series.value = data.series

        options.value = {
            ...options.value,
            labels: data.labels
        }
    },

    onError(error) {
        console.error("Failed to load revenue by category:", error)
    }
})

watch(dateRange, () => {
    revenueResource.reload()
}, { deep: true })
</script>
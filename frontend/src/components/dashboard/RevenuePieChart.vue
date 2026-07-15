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
import { ref } from "vue"
import { createResource } from "frappe-ui"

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

createResource({
    url: "hms_dashboard.api.dashboard_revenue_by_category.get_revenue_by_category",
    auto: true,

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
</script>
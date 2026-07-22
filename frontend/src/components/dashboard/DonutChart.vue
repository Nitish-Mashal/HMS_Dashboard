<template>
    <div>
        <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">

            <div class="font-semibold text-sm mb-4">
                Department-wise OPD Visits
            </div>

            <apexchart type="donut" height="260" :options="options" :series="series" />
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

const series = ref([1])

const isMobile = window.innerWidth < 768

const desktopOptions = {
    labels: [],

    chart: {
        width: "100%",
        toolbar: {
            show: false
        }
    },

    legend: {
        position: "right",
        width: 140,
        fontSize: "12px",
        itemMargin: {
            vertical: 4
        },
        markers: {
            width: 10,
            height: 10,
            radius: 10
        }
    },

    plotOptions: {
        pie: {
            customScale: 0.8,
            offsetX: -10,
            donut: {
                size: "70%"
            }
        }
    },

    dataLabels: {
        enabled: true
    },

    stroke: {
        width: 2
    }
}

const mobileOptions = {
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
    }
}

const options = ref({
    ...(isMobile ? mobileOptions : desktopOptions),
    labels: ["No data"],
    legend: {
        ...(isMobile ? mobileOptions : desktopOptions).legend,
        position: "right"
    }
})

const departmentResource = createResource({
    url: "hms_dashboard.api.department.get_department_wise_opd",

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
        const labels = data.labels && data.labels.length ? data.labels : ["No data"]
        const values = data.values && data.values.length ? data.values : [1]

        options.value = {
            ...(isMobile ? mobileOptions : desktopOptions),
            labels
        }

        series.value = values
    },

    onError(error) {
        console.error("Failed to load department-wise OPD data:", error)
    }
})

watch(dateRange, () => {
    departmentResource.reload()
}, { deep: true })
</script>

<style scoped>
:deep(.apexcharts-legend)::-webkit-scrollbar {
    width: 4px;
}

:deep(.apexcharts-legend)::-webkit-scrollbar-track {
    background: #f1f5f9;
}

:deep(.apexcharts-legend)::-webkit-scrollbar-thumb {
    background: #cbd5e1;
    border-radius: 10px;
}

:deep(.apexcharts-legend)::-webkit-scrollbar-thumb:hover {
    background: #94a3b8;
}

:deep(.apexcharts-legend) {
    scrollbar-width: thin;
    scrollbar-color: #cbd5e1 #f1f5f9;
}
</style>
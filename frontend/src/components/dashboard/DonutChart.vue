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
import { ref } from "vue"
import { createResource } from "frappe-ui"

const series = ref([])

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

const options = ref(isMobile ? mobileOptions : desktopOptions)

createResource({
    url: "hms_dashboard.api.department.get_department_wise_opd",

    auto: true,

    onSuccess(data) {
        options.value = {
            ...(isMobile ? mobileOptions : desktopOptions),
            labels: data.labels
        }

        series.value = data.values
    },

    onError(error) {
        console.error("Failed to load department-wise OPD data:", error)
    }
})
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
<template>
    <div>

        <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">

            <!-- Header -->
            <div class="flex items-center justify-between mb-4">

                <div class="font-semibold text-lg">
                    OPD Visit Trend
                </div>

                <el-select v-model="filter" size="default" style="width:120px" @change="reloadChart">
                    <el-option label="Daily" value="daily" />

                    <el-option label="Weekly" value="weekly" />

                    <el-option label="Monthly" value="monthly" />

                    <el-option label="Yearly" value="yearly" />
                </el-select>

            </div>

            <apexchart height="250" type="area" :options="chartOptions" :series="series" />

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

const filter = ref("daily")

const series = ref([
    {
        name: "OPD",
        data: []
    }
])

const chartOptions = ref({
    chart: {
        toolbar: {
            show: false
        },
        zoom: {
            enabled: false
        }
    },

    stroke: {
        curve: "smooth",
        width: 3
    },

    colors: ["#14B8A6"],

    fill: {
        type: "gradient",
        gradient: {
            shadeIntensity: 1,
            opacityFrom: 0.45,
            opacityTo: 0.08
        }
    },

    dataLabels: {
        enabled: false
    },

    markers: {
        size: 5,
        colors: ["#fff"],
        strokeColors: "#14B8A6",
        strokeWidth: 2
    },

    xaxis: {
        categories: []
    },

    yaxis: {
        labels: {
            formatter(value) {
                return Math.round(value)
            }
        }
    },

    grid: {
        borderColor: "#E5E7EB"
    }

})

const opdTrend = createResource({

    url: "hms_dashboard.api.opdvisits.get_opd_visit_trend",

    auto: true,

    makeParams() {
        const params = {
            filter: filter.value
        }

        if (dateRange.value && dateRange.value.length === 2) {
            params.from_date = dateRange.value[0]
            params.to_date = dateRange.value[1]
        }

        return params
    },

    onSuccess(data) {

        chartOptions.value = {
            ...chartOptions.value,

            xaxis: {
                categories: data.labels
            }
        }

        series.value = [
            {
                name: "OPD",
                data: data.values
            }
        ]

    },

    onError(error) {

        console.log(error)

    }

})

function reloadChart() {
    opdTrend.reload()
}

watch(filter, () => {
    reloadChart()
})

watch(dateRange, () => {
    reloadChart()
}, { deep: true })
</script>

<style scoped>
:deep(.el-input__wrapper) {
    border-radius: 10px;
    box-shadow: none !important;
    border: 1px solid #e5e7eb;
}

:deep(.el-select) {
    width: 120px;
}
</style>
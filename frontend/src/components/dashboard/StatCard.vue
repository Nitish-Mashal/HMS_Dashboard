<template>
    <div class="w-full">
        <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">
            <div v-for="stat in stats" :key="stat.title" @click="navigate(stat.route)"
                class="bg-white rounded-2xl border border-gray-100 shadow-sm p-3 flex items-center gap-5 min-w-0 cursor-pointer hover:shadow-md transition-all duration-200">
                <div class="w-14 h-14 rounded-full flex items-center justify-center shrink-0" :class="stat.imageBg">
                    <img :src="stat.image" class="w-6 h-6 object-contain" />
                </div>

                <div class="flex-1 min-w-0">
                    <p class="text-gray-800 text-sm font-semibold truncate">
                        {{ stat.title }}
                    </p>

                    <h2 class="text-4xl font-semibold mt-2">
                        {{ stat.value }}
                    </h2>

                    <div class="flex items-center mt-2">
                        <span class="font-semibold" :class="stat.isPositive ? 'text-emerald-600' : 'text-red-600'">
                            {{ stat.isPositive ? "↗" : "↘" }}
                            {{ stat.growth }}%
                        </span>

                        <span class="ml-2 text-gray-500 text-sm">
                            {{ stat.comparison }}
                        </span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, watch } from "vue"
import { createResource } from "frappe-ui"
import { useDashboardStore } from "@/stores/dashboard"
import { storeToRefs } from "pinia"

const dashboardStore = useDashboardStore()

const { dateRange } = storeToRefs(dashboardStore)

const stats = ref([
    {
        title: "Total OPD Visits",
        value: 0,
        growth: 0,
        comparison: "",
        image: "/files/Profile.png",
        imageBg: "bg-teal-100",
        isPositive: true,
        route: "/desk/patient-appointment"
    },
    {
        title: "Total IPD Admissions",
        value: "0",
        growth: "0",
        comparison: "",
        image: "/files/single-bed.png",
        imageBg: "bg-blue-100",
        isPositive: true,
        route: "/desk/inpatient-record"
    },
    {
        title: "Total Revenue",
        value: "₹",
        growth: "",
        comparison: "",
        image: "/files/indian-rupee-sign.png",
        imageBg: "bg-purple-100",
        isPositive: true,
        route: "/desk/sales-invoice"
    },
    {
        title: "Average Bill Value",
        value: "₹",
        growth: "",
        comparison: "",
        image: "/files/Note-Pencil.png",
        imageBg: "bg-orange-100",
        isPositive: true,
        route: "/desk/sales-invoice"
    }
])

const navigate = (route) => {
    if (!route) return
    window.open(route, "_blank")
}

const statsResource = createResource({
    url: "hms_dashboard.api.dashboard_stats_cards.get_dashboard_stats_cards",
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
        stats.value = stats.value.map(stat => {
            const apiStat = data.find(d => d.title === stat.title)

            return apiStat
                ? {
                    ...stat,
                    value: apiStat.value,
                    growth: apiStat.growth,
                    comparison: apiStat.comparison,
                    isPositive: apiStat.is_positive
                }
                : stat
        })
    },

    onError(error) {
        console.error("Failed to load dashboard statistics:", error)
    }
})

watch(dateRange, () => {
    statsResource.reload()
}, { deep: true })

</script>
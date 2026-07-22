<template>
    <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">
        <!-- Header -->
        <div class="flex items-baseline gap-2 mb-6 text-sm">
            <div class="font-semibold text-slate-800">
                Top 5 Doctors
            </div>
            <span class="text-sm text-gray-500">
                (By OPD Visits)
            </span>
        </div>

        <!-- Doctor List -->
        <div v-for="doctor in doctors" :key="doctor.name" class="flex items-center gap-4 mb-6 last:mb-0">
            <!-- Doctor Name -->
            <div class="w-36 text-sm font-medium text-slate-700 truncate">
                {{ doctor.name }}
            </div>

            <!-- Progress -->
            <div class="flex items-center flex-1 gap-3">
                <div class="flex-1 h-3 bg-gray-200 rounded-full overflow-hidden">
                    <div class="h-full rounded-full bg-gradient-to-r from-teal-400 to-cyan-500 transition-all duration-500"
                        :style="{ width: getWidth(doctor.value) + '%' }"></div>
                </div>

                <div class="w-12 text-right text-sm font-semibold text-slate-800">
                    {{ doctor.value }}
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, computed, watch } from "vue"
import { createResource } from "frappe-ui"
import { storeToRefs } from "pinia"
import { useDashboardStore } from "@/stores/dashboard"

const dashboardStore = useDashboardStore()
const { dateRange } = storeToRefs(dashboardStore)

const doctors = ref([])

const maxValue = computed(() => {
    if (!doctors.value.length) return 1

    return Math.max(...doctors.value.map(d => d.value))
})

const getWidth = (value) => {
    return (value / maxValue.value) * 100
}

const topDoctorsResource = createResource({
    url: "hms_dashboard.api.dashboard_top_doctors.get_top_doctors",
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
        doctors.value = data.map(row => ({
            name: row.practitioner_name,
            value: row.value
        }))
    },

    onError(error) {
        console.error("Failed to load top doctors:", error)
    }
})

watch(dateRange, () => {
    topDoctorsResource.reload()
}, { deep: true })
</script>
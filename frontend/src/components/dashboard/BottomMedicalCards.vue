<template>
    <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-5">
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4">

            <div v-for="(item, index) in cards" :key="item.title" class="flex items-center gap-4 px-4 py-2 relative">
                <!-- Divider -->
                <div v-if="index !== cards.length - 1"
                    class="hidden lg:block absolute right-0 top-3 bottom-3 w-px bg-gray-200"></div>

                <!-- Icon -->
                <div class="w-16 h-16 rounded-full flex items-center justify-center shrink-0" :class="item.bg">
                    <img :src="item.image" class="w-8 h-8 object-contain">
                </div>

                <!-- Content -->
                <div>
                    <p class="text-gray-900 font-medium text-sm">
                        {{ item.title }}
                    </p>

                    <h2 class="text-4xl font-semibold text-slate-900 leading-tight mt-1">
                        {{ item.value }}
                    </h2>

                    <div class="flex items-center mt-1 text-sm">
                        <span :class="item.positive ? 'text-emerald-600' : 'text-red-500'" class="font-semibold">
                            {{ item.positive ? "↗" : "↘" }}
                            {{ item.growth }}
                        </span>

                        <span class="ml-2 text-gray-500">
                            {{ item.comparison }}
                        </span>
                    </div>
                </div>

            </div>

        </div>
    </div>
</template>

<script setup>
import { createResource } from "frappe-ui"
import { ref } from "vue"

const cards = ref([
    {
        title: "New Patients",
        value: 0,
        growth: 0,
        comparison: "",
        positive: true,
        image: "/Profile.png",
        bg: "bg-cyan-100",
    },
    {
        title: "Lab Tests",
        value: 0,
        growth: 0,
        comparison: "",
        positive: true,
        image: "/lab.png",
        bg: "bg-cyan-100",
    },
    {
        title: "Pharmacy Sales",
        value: 0,
        growth: 0,
        comparison: "",
        positive: true,
        image: "/capsule.png",
        bg: "bg-cyan-100",
    },
    {
        title: "Pending Dues",
        value: 0,
        growth: 0,
        comparison: "",
        positive: true,
        image: "/receipt.png",
        bg: "bg-cyan-100",
    }
]);

createResource({
    url: "hms_dashboard.api.dashboard_summary_cards.get_dashboard_summary_cards",
    auto: true,

    onSuccess(data) {
        cards.value = cards.value.map(card => {
            const apiCard = data.find(d => d.title === card.title)

            return apiCard
                ? {
                    ...card,
                    value: apiCard.value,
                    growth: apiCard.growth + "%",
                    positive: apiCard.positive,
                    comparison: apiCard.comparison,
                }
                : card
        })
    }
})

</script>
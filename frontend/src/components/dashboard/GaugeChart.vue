<template>
    <div>
        <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">

            <div class="font-semibold text-sm">
                IPD Occupancy
            </div>

            <apexchart type="radialBar" height="260" :options="options" :series="series" />

            <div class="text-center text-gray-700 text-[16px]">
                Occupied Beds

                <div class="font-semibold text-gray-900">
                    {{ occupied }}/{{ total }}
                </div>
            </div>

        </div>
    </div>
</template>

<script setup>
import { ref } from "vue"
import { createResource } from "frappe-ui"

const series = ref([0])

const occupied = ref(0)

const total = ref(0)

const options = {

    plotOptions: {

        radialBar: {

            startAngle: -90,

            endAngle: 90,

            hollow: {
                size: "60%"
            },

            track: {
                background: "#E5E7EB"
            },

            dataLabels: {

                name: {
                    show: false
                },

                value: {
                    fontSize: "20px"
                }

            }

        }

    },

    colors: ["#14B8A6"]

}

createResource({

    url: "hms_dashboard.api.ipd.get_ipd_occupancy",

    auto: true,

    onSuccess(data) {

        series.value = [data.percentage]

        occupied.value = data.occupied

        total.value = data.total

    },

    onError(error) {

        console.error(error)

    }

})
</script>
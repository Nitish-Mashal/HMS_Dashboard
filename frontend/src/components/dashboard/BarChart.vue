<template>
    <div>
        <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">

            <div class="font-semibold text-sm">
                Revenue Trend
            </div>

            <apexchart height="260" type="bar" :options="options" :series="series" />
        </div>
    </div>
</template>

<script setup>

const series = [{

    data: [34, 24, 45, 34, 41, 42, 46]

}]

const options = {

    chart: {

        toolbar: { show: false }

    },

    colors: ["#14B8A6"],

    plotOptions: {

        bar: {

            borderRadius: 8,

            columnWidth: "35%"

        }

    },

    xaxis: {

        categories: [
            "01",
            "08",
            "15",
            "22",
            "31"
        ]

    }

}

</script>
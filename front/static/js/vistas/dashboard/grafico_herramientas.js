export async function generar_grafico(claves, valor) {

    const opciones = {
        chart: {
            type: "donut",
            width: "100%",
            height: 350,
            parentHeightOffset: 0
        },
        series: valor,
        labels: claves,
        responsive: [
            {
                breakpoint: 9999,
                options: {
                    chart: {
                        width: "100%"
                    }
                }
            }
        ]
    };

    const grafico = new ApexCharts(
        document.querySelector("#grafico-estados"),
        opciones
    );

    grafico.render();
}
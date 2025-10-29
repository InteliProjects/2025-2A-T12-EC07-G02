"use client";

import { useParams, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import Sidebar from "@/app/components/Sidebar";
import { FaRegClock } from "react-icons/fa6";
import { TbAlertTriangle, TbActivity } from "react-icons/tb";
import { FiCpu } from "react-icons/fi";
import { FaRegCalendar } from "react-icons/fa";
import { HiOutlineArrowNarrowLeft } from "react-icons/hi";
import axios from "axios";

type Pump = {
  code: string;
  id: number;
  location: string;
  contractor: string;
  mean_time: number;
};

type Maintenance = {
  id: number;
  machine_id: number;
  note: string;
  timestamp: string; // ISO
};

type Prediction = {
  id: number;
  machine_id: number;
  model_id: number;
  prediction: number;
  button_request: boolean;
  timestamp: string;
};

export default function PumpPage() {
  const router = useRouter();
  const params = useParams<{ id: string }>();
  const id = params?.id;

  const [pump, setPump] = useState<Pump | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [maintenances, setMaintenances] = useState<Maintenance[]>([]);
  const [loadingMaint, setLoadingMaint] = useState(true);
  const [maintError, setMaintError] = useState<string | null>(null);
  const [pred, setPred] = useState<Prediction | null>(null);
  const [loadingPred, setLoadingPred] = useState(true);
  const [predError, setPredError] = useState<string | null>(null);
  const [loadingButton, setLoadingButton] = useState(false);
  const [buttonError, setButtonError] = useState<string | null>(null);

  function formatPtBR(iso: string) {
    return new Date(iso).toLocaleString("pt-BR", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  }

  function formatPtBR(iso: string) {
    return new Date(iso).toLocaleString("pt-BR", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  }

  function addDays(iso: string, days: number) {
    const d = new Date(iso);
    d.setDate(d.getDate() + days);
    return d;
  }

  function diffDays(from: Date, to: Date) {
    return Math.ceil((to.getTime() - from.getTime()) / (1000 * 60 * 60 * 24));
  }

  const handlePredict = async () => {
    if (!id) return;
    setLoadingButton(true);
    setButtonError(null);

    try {
      const response = await axios.post<Prediction>(
        `http://localhost:8000/api/predict/${id}`
      );

      // Atualiza o estado da predição com o novo resultado
      setPred(response.data);

      alert("Predição gerada com sucesso!");
    } catch (error) {
      console.error("Erro ao rodar algoritmo:", error);
      setButtonError("Não foi possível rodar a predição.");
    } finally {
      setLoadingButton(false);
    }
  };

  useEffect(() => {
    if (!id) return;

    const fetchData = async () => {
      setLoading(true);
      setLoadingMaint(true);
      setLoadingPred(true);
      setError(null);
      setMaintError(null);
      setPredError(null);

      const token = localStorage.getItem("access_token");

      if (!token) {
        router.push("/");
        return;
      }

      try {
        const headers = {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        };

        const [pumpRes, maintRes, predRes] = await Promise.all([
          axios.get<Pump>(`http://localhost:8000/api/machine/${id}`, {
            headers,
          }),
          axios.get<Maintenance[]>(
            "http://localhost:8000/api/maintenance/all",
            { params: { skip: 0, limit: 100 }, headers }
          ),
          axios.get<Prediction>(
            `http://localhost:8000/api/prediction-mademachine_id/${id}`,
            { headers }
          ),
        ]);

        setPump(pumpRes.data);

        const list = maintRes.data.filter((m) => m.machine_id === Number(id));
        setMaintenances(list);

        setPred(predRes.data);
      } catch (err) {
        console.error("erro ao buscar dados:", err);

        if (err.response?.status === 401) {
          localStorage.removeItem("token");
          router.push("/");
          return;
        }

        setError("Não foi possível carregar a bomba.");
        setMaintError("Não foi possível carregar o histórico de manutenções.");
        setPredError("Não foi possível carregar a predição.");
      } finally {
        setLoading(false);
        setLoadingMaint(false);
        setLoadingPred(false);
      }
    };

    fetchData();
  }, [id]);

  // imagem mock por enquanto
  const image =
    "https://atlascopco.scene7.com/is/image/atlascopco/ITU-64S17+ELEresized?$landscape1600$&fmt=png-alpha&fit=stretch,1";

  return (
    <div className="bg-white min-h-screen">
      <Sidebar />

      <div className="flex ml-[220px] p-6 pb-0 pl-36 gap-12">
        <button
          className="flex items-center px-4 rounded-md border border-gray-200 text-black gap-6 hover:cursor-pointer"
          onClick={() => router.push("/pumps")}
        >
          <HiOutlineArrowNarrowLeft /> Voltar
        </button>

        <div>
          <h2 className="text-2xl text-black font-semibold">
            {loading ? "Carregando..." : pump?.code ?? "-"}
          </h2>
          <span className="text-gray-400">
            {!loading && (pump?.location ?? "-")}
          </span>
        </div>
      </div>

      {error && (
        <div className="ml-[220px] mt-6 pl-36 text-red-600">{error}</div>
      )}

      <main className="flex ml-[100px] p-32 pt-16">
        {/* COLUNA ESQUERDA */}
        <div className="flex flex-col items-center w-[40%] p-4 gap-8">
          <section className="flex flex-col items-center justify-around w-[350px] min-h-[500px] border rounded-lg shadow-sm bg-white p-8">
            <h3 className="text-lg text-black text-left w-full">Equipamento</h3>
            <img src={image} alt="Imagem da bomba" className="w-full" />
            <div className="w-full">
              <p className="flex justify-between text-md text-gray-400 mb-2">
                Empresa:{" "}
                <span className="text-black">{pump?.contractor ?? "-"}</span>
              </p>
              {/* <p className="flex justify-between text-md text-gray-400 mt-2 mb-2">Potência: </p>
                            <p className="flex justify-between text-md text-gray-400 mt-2 mb-2">Vazão: </p>
                            <p className="flex justify-between text-md text-gray-400 mt-2">Pressão: </p> */}
            </div>
          </section>

          <section className="flex flex-col items-center justify-around w-[350px] min-h-[100px] border rounded-lg shadow-sm bg-white p-8 text-left">
            <h3 className="flex items-center font-semibold text-lg text-black w-full pb-4">
              <FaRegClock className="pr-1" />
              Tempo médio de uso
            </h3>
            <span className="text-2xl font-bold text-black w-full">
              {pump ? `${pump.mean_time} horas` : "-"}
            </span>
            <p className="text-gray-400 w-full">
              Baseado no histórico de operação
            </p>
          </section>
        </div>

        {/* COLUNA DIREITA */}
        <div className="w-[60%] p-4">
          <section className="flex flex-col items-center justify-around border rounded-lg shadow-sm bg-white p-8">
            <h3 className="flex items-center font-semibold text-lg text-black w-full gap-4">
              <TbAlertTriangle className="text-red-500" /> Predição de falha
            </h3>
            <p className="flex justify-between text-sm text-gray-400 mb-2 w-full">
              Análise preditiva baseada em algoritmos de machine learning
            </p>

            {loadingPred && (
              <p className="text-gray-500 w-full mt-4">
                Carregando predição...
              </p>
            )}
            {predError && (
              <p className="text-red-600 w-full mt-4">{predError}</p>
            )}

            {!loadingPred && !predError && pred && (
              <div className="w-full mt-6">
                <div className="flex w-full">
                  {/* Coluna esquerda */}
                  <div className="w-1/2">
                    <p className="flex justify-between text-md text-gray-400 mb-2">
                      Tempo previsto até a próxima falha
                    </p>
                    <span className="font-bold text-2xl text-red-500">
                      {pred.prediction}{" "}
                      {pred.prediction === 1 ? "hora" : "horas"}
                    </span>

                    {/* <p className="flex justify-between text-md text-gray-400 mt-4">
                                            Data prevista da falha
                                        </p>
                                        {(() => {
                                            const predictedDate = addDays(pred.timestamp, pred.prediction);
                                            const daysFromNow = diffDays(new Date(), predictedDate);
                                            return (
                                                <p className="text-gray-500">
                                                    <span className="text-lg font-semibold text-black">
                                                        {predictedDate.toLocaleDateString("pt-BR")}
                                                    </span>{" "}
                                                    ({daysFromNow >= 0 ? `Daqui a ${daysFromNow} dias` : `${Math.abs(daysFromNow)} dias atrás`})
                                                </p>
                                            );
                                        })()} */}
                  </div>

                  {/* Coluna direita */}
                  <div className="w-1/2">
                    {/* <p className="flex justify-between text-md text-gray-400 mb-2">Modelo utilizado</p>
                                        <span className="font-bold text-md text-black">
                                            ID {pred.model_id} {pred.button_request ? "(manual)" : "(automático)"}
                                        </span> */}

                    <p className="flex justify-between text-md text-gray-400 mt-4">
                      Última predição
                    </p>
                    <p className="text-gray-500">
                      <span className="text-lg font-semibold text-black">
                        {formatPtBR(pred.timestamp)}
                      </span>
                    </p>

                    {/* Se no futuro o backend devolver precisão/confiabilidade, renderize aqui */}
                    <p className="flex justify-between text-md text-gray-400 mt-4">
                      Métrica do modelo
                    </p>
                    <span className="font-bold text-2xl text-green-400">
                      83.50%
                    </span>
                  </div>
                </div>
              </div>
            )}
          </section>

          <section className="flex flex-col items-center justify-around border rounded-lg shadow-sm bg-white p-8 mt-8">
            <h3 className="flex items-center font-semibold text-lg text-black w-full gap-4">
              <FiCpu /> Predição de falha
            </h3>
            <div className="flex w-full">
              <p className="w-1/2 text-gray-400">
                <span className="flex items-center mt-4 gap-2">
                  <TbActivity /> Última predição: 30 minutos atrás
                </span>
                Modelo: XGBoost - Confiabilidade alta
              </p>

              <div className="w-1/2 flex items-center justify-center">
                <button
                  onClick={handlePredict}
                  disabled={loadingButton}
                  className={`flex items-center justify-center gap-2 py-2 px-4 rounded-md text-sm font-medium transition-colors w-[70%]
                                        ${
                                          loadingButton
                                            ? "bg-gray-400 cursor-not-allowed"
                                            : "bg-[#1E192E] hover:bg-[#1E192E]/90"
                                        }`}
                >
                  <FiCpu />
                  {loadingButton
                    ? "Processando..."
                    : "Rodar algoritmo de predição"}
                </button>
                {buttonError && (
                  <p className="text-red-500 mt-2">{buttonError}</p>
                )}
              </div>
            </div>
          </section>

          <section className="flex flex-col items-center justify-around border rounded-lg shadow-sm bg-white p-8 mt-8">
            <h3 className="flex items-center text-lg text-black text-left w-full gap-2">
              <FaRegCalendar /> Histórico recente
            </h3>

            {loadingMaint && (
              <p className="text-gray-500 w-full mt-4">
                Carregando histórico...
              </p>
            )}

            {maintError && (
              <p className="text-red-600 w-full mt-4">{maintError}</p>
            )}

            {!loadingMaint && !maintError && maintenances.length === 0 && (
              <p className="text-gray-500 w-full mt-4">
                Nenhuma manutenção encontrada.
              </p>
            )}

            {!loadingMaint && !maintError && maintenances.length > 0 && (
              <div className="divide-y divide-gray-200 w-full mt-4">
                {maintenances
                  .sort(
                    (a, b) => +new Date(b.timestamp) - +new Date(a.timestamp)
                  ) // mais recentes primeiro
                  .map((m) => (
                    <div key={m.id} className="flex justify-between py-3">
                      <p className="text-gray-500">
                        <span className="text-black">Intervenção</span>
                        <br />
                        {m.note}
                      </p>
                      <p className="text-gray-500 text-right">
                        <span className="text-black">
                          {formatPtBR(m.timestamp)}
                        </span>
                        <br />
                        {/* se o backend trouxer status no futuro, renderize aqui */}
                      </p>
                    </div>
                  ))}
              </div>
            )}
          </section>
        </div>
      </main>
    </div>
  );
}

import { ProductActiveResponse } from "./product.model";

export type PrestamoEstado = 'Pendiente' | 'En_Curso' | 'Finalizado' | 'Rechazado';

export interface PrestamoResponseUser {
  Id: string;
  Request_Date: string;
  Return_Date?: string | null;
  Status: PrestamoEstado;
  product: ProductActiveResponse;
}
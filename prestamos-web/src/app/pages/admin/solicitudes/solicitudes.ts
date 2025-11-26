import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';

export enum PrestamoEstado {
  Pendiente = 'Pendiente',
  En_Curso = 'En Curso',
  Finalizado = 'Finalizado',
  Rechazado = 'Rechazado'
}

interface PrestamoResponse {
  Id: string;
  Request_Date: string;
  Return_Date?: string;
  Status: string;
  product: {
    Description: string;
    Status: boolean;
    Department?: string;
  };
  user: {
    Id: string;
    Name: string;
    Last_Name: string;
  };
}

@Component({
  selector: 'app-solicitudes',
  templateUrl: './solicitudes.html',
  styleUrls: ['./solicitudes.css']
})
export class Solicitudes implements OnInit {
  PrestamoEstado = PrestamoEstado;
  activeTab: PrestamoEstado = PrestamoEstado.Pendiente;
  prestamos: PrestamoResponse[] = [];
  userName: string = localStorage.getItem('user_name') || '';

  private apiUrl = 'http://127.0.0.1:8000/prestamos/search/status/admin';

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.cargarPrestamos();
  }

  cambiarTab(tab: PrestamoEstado) {
    this.activeTab = tab;
    this.cargarPrestamos();
  }

  cargarPrestamos() {
    this.http.get<PrestamoResponse[]>(
      `${this.apiUrl}?estado=${this.activeTab}&user_name=${this.userName}`
    ).subscribe({
      next: (data) => this.prestamos = data,
      error: () => this.prestamos = []
    });
  }

  aprobar(id: string) {
    this.http.post(`http://127.0.0.1:8000/prestamos/request/${id}?respuesta=true`, {})
      .subscribe({
        next: () => {
          alert('Préstamo aprobado ✅');
          this.cargarPrestamos();
        },
        error: (err) => console.error('Error al aprobar', err)
      });
  }

  rechazar(id: string) {
    this.http.post(`http://127.0.0.1:8000/prestamos/request/${id}?respuesta=false`, {})
      .subscribe({
        next: () => {
          alert('Préstamo rechazado ❌');
          this.cargarPrestamos();
        },
        error: (err) => console.error('Error al rechazar', err)
      });
  }

  finalizar(id: string) {
    const now = new Date().toISOString();
    const body = { "return date": now };

    this.http.patch(`http://127.0.0.1:8000/prestamos/modify/${id}`, body)
      .subscribe({
        next: () => {
          alert('Préstamo finalizado 📅');
          this.cargarPrestamos();
        },
        error: (err) => console.error('Error al finalizar', err)
      });
  }
}
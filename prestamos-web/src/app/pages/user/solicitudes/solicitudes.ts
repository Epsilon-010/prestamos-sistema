import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';

interface Product {
  Id: string;
  Image_Url: string | null;
  Product_Name: string;
  Description: string;
}

interface Prestamo {
  Id: string;
  Request_Date: string;
  Return_Date?: string | null;
  Status: 'Pendiente' | 'En_Curso' | 'Finalizado' | 'Rechazado';
  product: Product;
}

@Component({
  selector: 'app-prestamos',
  standalone: true,
  imports: [],
  templateUrl: './solicitudes.html',
  styleUrls: ['./solicitudes.css']
})
export class SolicitudesUser implements OnInit {
  estados: Prestamo['Status'][] = ['Pendiente', 'En_Curso', 'Finalizado', 'Rechazado'];
  selectedEstado: Prestamo['Status'] = 'Pendiente';
  prestamos: Prestamo[] = [];
  loading = false;
  error = '';
  userName = '';

  private apiUrl = 'http://127.0.0.1:8000/prestamos/search/status';

  constructor(private http: HttpClient) {}

  ngOnInit(): void {
    this.userName = localStorage.getItem('user_name') || '';
    if (!this.userName) {
      this.error = 'No hay usuario en sesión. Inicia sesión para ver tus préstamos.';
      return;
    }
    this.cargarPrestamos();
  }

  setEstado(estado: Prestamo['Status']) {
    if (this.selectedEstado === estado) return;
    this.selectedEstado = estado;
    this.cargarPrestamos();
  }

  cargarPrestamos() {
    this.loading = true;
    this.error = '';
    this.http
      .get<Prestamo[]>(`${this.apiUrl}?estado=${this.selectedEstado}&user_name=${this.userName}`)
      .subscribe({
        next: (res) => {
          this.prestamos = res ?? [];
          this.loading = false;
        },
        error: () => {
          this.loading = false;
          this.prestamos = [];
          this.error = 'No se pudieron cargar los préstamos. Inténtalo más tarde.';
        }
      });
  }

  trackByPrestamoId(_: number, p: Prestamo) {
    return p.Id;
  }

  getStatusClass(status: Prestamo['Status']) {
    switch (status) {
      case 'Pendiente': return 'badge pending';
      case 'En_Curso': return 'badge progress';
      case 'Finalizado': return 'badge done';
      case 'Rechazado': return 'badge rejected';
      default: return 'badge';
    }
  }

  fallbackImage(event: Event) {
    (event.target as HTMLImageElement).src = 'assets/placeholder.png';
  }
}
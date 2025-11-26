import { ChangeDetectionStrategy, Component, EventEmitter, Output } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { ProductsService } from '../../../../core/services/product.service';
import { ProductObject } from '../../../../core/models/product.model';

@Component({
  selector: 'app-modal',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './modal.html',
  styleUrls: ['./modal.css'],
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Modal {
  @Output() saved = new EventEmitter<ProductObject>();
  @Output() cancelled = new EventEmitter<void>();

  item = {
    nombre: '',
    codigo: '',
    categoria: '',
    descripcion: ''
  };
  selectedFile: File | null = null;
  preview: string | ArrayBuffer | null = null;

  constructor(private productsService: ProductsService) {}

  onFileSelected(event: any) {
    const file: File = event.target.files[0];
    if (file) {
      this.selectedFile = file;
      const reader = new FileReader();
      reader.onload = e => this.preview = reader.result;
      reader.readAsDataURL(file);
    }
  }

  onSubmit() {
    if (!this.item.nombre || !this.item.codigo || !this.item.categoria) return;

    const formData = new FormData();
    formData.append('name', this.item.nombre);
    formData.append('num', this.item.codigo);
    formData.append('description', this.item.descripcion);
    formData.append('category', this.item.categoria);

    const userName = localStorage.getItem('user_name') || '';
    formData.append('user_name', userName);

    if (this.selectedFile) formData.append('file', this.selectedFile);

    this.productsService.createProduct(formData).subscribe({
      next: (res) => {
        this.saved.emit(res);
        this.resetForm();
      },
      error: (err) => console.error('Error al crear producto:', err)
    });
  }

  onCancel() {
    this.cancelled.emit();
    this.resetForm();
  }

  private resetForm() {
    this.item = { nombre: '', codigo: '', categoria: '', descripcion: '' };
    this.selectedFile = null;
    this.preview = null;
  }
}
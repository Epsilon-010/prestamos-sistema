import { ChangeDetectionStrategy, Component, EventEmitter, Input, Output } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { ProductsService } from '../../../../core/services/product.service';
import { ProductObject } from '../../../../core/models/product.model';

@Component({
  selector: 'app-modal-edit',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './modal-edit.html',
  styleUrls: ['./modal-edit.css'],
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ModalEdit {

  @Input() product: ProductObject | null = null;
  @Output() updated = new EventEmitter<ProductObject>();
  @Output() closed = new EventEmitter<void>();

  item = {
    nombre: '',
    codigo: '',
    categoria: '',
    departamento: '',
    descripcion: '',
    status: true
  };

  selectedFile: File | null = null;
  preview: string | ArrayBuffer | null = null;

  constructor(private productService: ProductsService) {}

  ngOnInit() {
    if (!this.product) return;
    this.item = {
      nombre: this.product.Product_Name,
      codigo: this.product.Num_Product,
      categoria: (this.product as any).Category ?? '',
      departamento: (this.product as any).Department ?? '',
      descripcion: this.product.Description,
      status: this.product.Status
    };
    this.preview = this.product.Image_Url ?? null;
  }

  onFileSelected(event: any) {
    const file: File = event.target.files[0];
    if (!file) return;
    this.selectedFile = file;
    const reader = new FileReader();
    reader.onload = () => this.preview = reader.result;
    reader.readAsDataURL(file);
  }

  onSubmit() {
    if (!this.product?.Id) return;
    const formData = new FormData();
    formData.append('name', this.item.nombre);
    formData.append('num', this.item.codigo);
    formData.append('description', this.item.descripcion);
    formData.append('category', this.item.categoria);
    formData.append('department', this.item.departamento);
    formData.append('status', String(this.item.status));
    if (this.selectedFile) formData.append('file', this.selectedFile);
    this.productService.updateProduct(this.product.Id, formData)
      .subscribe(res => {
        this.updated.emit(res);
        this.close();
      });
  }

  close() {
    this.closed.emit();
  }
}


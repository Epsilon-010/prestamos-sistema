import { Component, Input, Output, EventEmitter } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-header',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './header.html',
  styleUrls: ['./header.css']
})
export class HeaderUser {
  @Input() tipoMenu: string = '';
  @Output() filterChange = new EventEmitter<string>();
  @Output() searchChange = new EventEmitter<string>();

  currentFilter = 'encurso';
  searchText = '';

  setFilter(filter: string) {
    this.currentFilter = filter;
    this.filterChange.emit(filter);
  }

  emitSearch() {
    this.searchChange.emit(this.searchText);
  }
}
